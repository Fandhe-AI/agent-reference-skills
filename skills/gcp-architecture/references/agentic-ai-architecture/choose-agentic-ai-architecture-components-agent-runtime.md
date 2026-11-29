---
source: https://docs.cloud.google.com/architecture/choose-agentic-ai-architecture-components
---

# Choose agentic AI architecture components: agent runtime

Choosing where the agent application code, business logic and orchestration run: Agent Runtime on Gemini Enterprise Agent Platform, Cloud Run, or GKE, with each option's languages, protocols, memory, scalability, observability and security features.

## Signature / Usage

### Choose an agent runtime

- The agent runtime runs the application code, business logic and orchestration written with your agent development framework; from there the application calls the models hosted by your chosen model runtime.
- Google Cloud offers agent hosting from fully managed low-overhead environments to full-control infrastructure; Agent Platform is architected so you can choose the runtime layer and service layer that fit.
- "If you already manage applications on Cloud Run or on GKE, you can accelerate development and simplify long-term operations by using the same platform for your agentic workload."

### Agent Runtime

A fully managed, opinionated runtime to deploy, operate and scale agentic applications, abstracting away infrastructure.

- **Programming language and framework flexibility**: develop agents with any supported frameworks.
- **Communication protocols**: orchestrates agents and tools using MCP and A2A; manages the runtime for these components but "it doesn't support the hosting of custom MCP servers".
- **Memory**: built-in managed memory, removing the need to configure external databases for core agent memory. Short-term: Agent Platform Sessions. Long-term: Memory Bank. Database search and retrieval: Cloud SQL or AlloyDB for PostgreSQL.
- **Scalability**: automatic scaling, no manual configuration.
- **Observability**: integrated logging, monitoring and tracing through Google Cloud Observability.
- **Security**: built-in service identity and Agent Identity for authenticated calls to Google Cloud APIs, other agents and tools; code execution in a secure, isolated, managed sandbox (Agent Platform Code Execution); customer-managed encryption keys (CMEK) in Cloud KMS; restricted IAM permissions and VPC firewall rules to help prevent unauthorized network calls.
- It accelerates the path to production with integrations for memory, agent evaluations, identity, governance, security and observability. For workloads with strict security requirements for private dependency management, Cloud Run and GKE offer an IAM-based configuration path.

### Cloud Run

A fully managed serverless platform to run agent application code in a stateless container: ideal to deploy the whole agent application, individual components or custom tools as scalable HTTP endpoints without managing infrastructure.

- **Programming language and framework flexibility**: any language and any agent framework packaged in a container.
- **Communication protocols**: gRPC, HTTPS, streaming HTTP responses and WebSockets; orchestrates agents and tools using MCP and A2A; host MCP clients and servers with streamable HTTP transport.
- **Memory**: instances are stateless and lose in-memory data after termination. For persistent memory connect a managed storage service:
  - Short-term: Memorystore for Redis; Agent Platform Sessions with Cloud Run; Firestore; ADK's `DatabaseSessionService` with Cloud SQL.
  - Long-term: Firestore; Memory Bank with Cloud Run.
  - Database search and retrieval: Cloud SQL; AlloyDB for PostgreSQL.
- **Scalability**: automatically scales instances with incoming traffic and down to zero, cost-effective for variable workloads.
- **Observability**: integrated logging, monitoring and tracing through Google Cloud Observability.
- **Security**: built-in service identity and integration with Agent Identity and Agent Registry (cryptographically verifiable agent identity, discovery, authenticated calls); run untested code in a secure environment with Cloud Run sandboxes or Agent Platform Code Execution; store sensitive data with secrets in Secret Manager; restrict IAM permissions and use VPC firewall rules.
- Reduces operational overhead and improves cost-effectiveness, but statelessness requires a storage service to manage context across a multi-step workflow. "The maximum request timeout for Cloud Run services is up to one hour, which might constrain long-running agentic tasks."

### GKE

A managed container orchestration service with granular control over the architecture and infrastructure; suited to complex agentic systems needing robust production-grade capabilities, or existing GKE customers adding an agentic workflow to an application.

- **Programming language and framework flexibility**: any language and framework packaged in a container.
- **Communication protocols**: orchestrates agents and tools using MCP and A2A; host MCP clients and servers as containers.
- **Memory**: pods are ephemeral, but stateful agents are possible with in-cluster resources or external services.
  - Short-term: Memorystore for Redis; Agent Platform Sessions with GKE; Firestore; ADK's `DatabaseSessionService` with Cloud SQL.
  - Long-term: Firestore; Memory Bank with GKE.
  - Database search and retrieval: StatefulSets and Persistent Volumes for durable in-cluster storage; Cloud SQL; AlloyDB for PostgreSQL.
- **Scalability**: clusters automatically provision and scale node pools (node auto-provisioning, cluster autoscaler).
- **Observability**: integrated logging, monitoring and tracing at cluster, node and pod levels with Google Cloud Observability; Managed Service for Prometheus for third-party and user-defined metrics.
- **Security**: Workload Identity Federation for GKE for authentication to Google Cloud APIs; GKE Sandbox to isolate untrusted code; Secret Manager for sensitive data; restricted IAM permissions, VPC firewall rules and Network Policies.
- Maximum control and flexibility to run complex, stateful agents, but "significant operational overhead and complexity": you configure and manage the cluster (node pools, networking, scaling policies), which needs more expertise and effort than a serverless platform.

## Options / Props

### Choose an agent runtime

| Use case | Agent runtime |
| --- | --- |
| You require an opinionated, managed runtime that includes integrations for memory, evaluation, identity, governance, and observability. | Agent Runtime on Gemini Enterprise Agent Platform |
| You require a container deployment and portability with a balance of flexibility and control to run your containerized agents like any other service. | Cloud Run |
| You require full control, with fine-grained control over the underlying infrastructure. Your platform team manages its own DevOps, Kubernetes APIs, or strict compliance and data residency requirements. | GKE |

### Runtime comparison

| Aspect | Agent Runtime | Cloud Run | GKE |
|---|---|---|---|
| Custom MCP servers | Not hosted | Hosted (streamable HTTP) | Hosted as containers |
| Memory | Built-in managed (Sessions, Memory Bank) | External services required (stateless) | In-cluster or external (ephemeral pods) |
| Scaling | Automatic | Automatic, to zero | Node pool provisioning and autoscaling |
| Sandbox for untrusted code | Agent Platform Code Execution | Cloud Run sandboxes or Agent Platform Code Execution | GKE Sandbox |
| Workload identity | Agent Identity, service identity | Service identity, Agent Identity and Agent Registry integration | Workload Identity Federation for GKE |
| Constraint named | Does not host custom MCP servers | Maximum request timeout up to one hour; stateless | Significant operational overhead and complexity |

## Notes

- Source: https://docs.cloud.google.com/architecture/choose-agentic-ai-architecture-components (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The tables in Options / Props other than the "Use case" tables summarize the source's prose; the source has no such tables.
- Product setup belongs to `gcp-agent-platform` (Agent Runtime), `gcp-run`, `gcp-gke`, `gcp-security` (Secret Manager, KMS) and `gcp-observability`.

## Related

- [choose-agentic-ai-architecture-components-memory-patterns-models.md](./choose-agentic-ai-architecture-components-memory-patterns-models.md)
- [choose-agentic-ai-architecture-components-frameworks-security-tools.md](./choose-agentic-ai-architecture-components-frameworks-security-tools.md)
- [multiagent-ai-system-architecture.md](./multiagent-ai-system-architecture.md)
