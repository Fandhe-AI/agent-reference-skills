---
source: https://docs.cloud.google.com/architecture/framework/perspectives/ai-ml/reliability
---

# AI and ML perspective: Reliability, modular and loosely coupled architecture

Second core principle of the AI and ML perspective reliability document: divide complex systems into small, self-contained components that interact through well-defined interfaces. This minimizes module dependencies, simplifies development and testing, enhances reproducibility, and improves fault tolerance by containing failures.

## Signature / Usage

### Implement small self-contained modules or components

- Separate the end-to-end system into modules each responsible for a function: data ingestion, feature transformation, model training, inference serving, or evaluation. Benefits: improved maintainability, increased scalability, reusability, and greater flexibility and agility.

#### Containerized microservices on GKE

- For complex systems or intricate generative AI pipelines needing fine-grained orchestration, package each distinct stage (data ingestion for diverse formats, preprocessing or feature engineering, distributed training or fine tuning of large foundation models, evaluation, serving) as an individual microservice in Docker containers on GKE.
- Use automated scaling (CPU and memory utilization or custom metrics like GPU utilization), rolling updates, and reproducible YAML manifests. Use GKE service discovery for communication; for asynchronous patterns use message queues like Pub/Sub. Suited to complex RAG applications whose stages are distinct services.

#### Serverless event-driven services

- Cloud Run or Cloud Run functions for event-driven tasks that benefit from serverless, automatic scaling: asynchronous tasks like preprocessing or smaller inference jobs. Trigger Cloud Run functions on events such as a new data file in Cloud Storage or model updates in Artifact Registry; use Cloud Run for web-hook tasks or services needing a container environment.
- They scale up rapidly and down to zero, and suit modular components in Agent Conversation workflows; orchestrate sequences with Workflows or Application Integration.

#### Agent Platform managed services

- Gemini Enterprise Agent Platform Pipelines orchestrate workflows built from modular steps.
- Package custom AI and ML code in Docker containers for Agent Platform custom training and Agent Platform prediction.
- Agent Platform Feature Store for modular feature engineering pipelines.
- Notebook environments such as Gemini Enterprise Agent Platform Workbench or Colab Enterprise for modular exploration and prototyping; organize code into reusable functions, classes, and scripts.

#### Agentic applications

- Agent Development Kit (ADK) provides modular capabilities like Tools and State. To interoperate with frameworks like LangChain, LangGraph, LlamaIndex, and Agent Platform, combine ADK with the Agent2Agent (A2A) protocol and the Model Context Protocol (MCP) to compose agentic workflows from diverse components.
- Deploy agents on Agent Runtime on Gemini Enterprise Agent Platform (managed runtime optimized for scalable agent deployment); for containerized agents use Cloud Run autoscaling.

### Design well-defined interfaces

Loose coupling means changes in one module have minimal impact on others and modules can be updated independently.

- **Protocol choice**: HTTP APIs following RESTful principles with JSON for universal access (endpoints represent actions on resources); gRPC with Protocol Buffers for high-performance internal microservice communication (define structures such as ModelInput, PredictionResult, or ADK Tool data in `.proto` files and generate language bindings); gRPC streaming for large datasets or continuous flows such as live text-to-speech or video, with gRPC services deployed on GKE.
- **Standardized and comprehensive documentation**: document AI and ML APIs with the OpenAPI Specification (paths, methods, parameters, request-response formats linked to JSON schemas, security); use Swagger Editor for authoring and visualization; generate client SDKs and server stubs with an AI-assisted IDE like Antigravity; integrate OpenAPI documentation into CI/CD.
- **Interaction with managed services like Agent Platform**: the Agent Platform SDK is preferred for development productivity (simplifies tasks and authentication); the REST API is an alternative when interoperability between system layers is required, for tools in languages without an SDK, or for fine-grained control.

### Use APIs to isolate modules and abstract implementation details

- **API Gateway**: centralized, secure entry point for externally exposed and managed APIs; simplifies access to serverless backends such as prediction, training, and data APIs; consolidates access points, enforces API contracts, manages API keys and OAuth 2.0; implement rate limiting and usage quotas to protect backends.
- **Cloud Endpoints**: streamlines API development and deployment on GKE and Cloud Run; generates API keys, provides integrated monitoring and tracing, and automates OpenAPI spec generation; for internal or controlled AI and ML APIs such as triggering training and managing feature stores.
- **Apigee**: enterprise-scale API management, especially for sophisticated generative AI APIs: advanced security (threat protection, OAuth 2.0), traffic management (caching, quotas, mediation), and analytics on usage patterns, performance, and engagement.

### Plan for graceful degradation

Component failures are unavoidable; graceful degradation keeps essential functions running, potentially with reduced performance. It is critical for latency-sensitive inference, distributed training, and generative AI.

- **Fault isolation**: implement the circuit breaker pattern with resilience libraries (Resilience4j in Java, CircuitBreaker in Python); to prevent cascading failures, configure thresholds based on AI and ML metrics like error rates and latency, and define fallbacks like simpler models and cached data.
- **Component redundancy**: implement redundancy and automatic failover for critical components: GKE multi-zone or regional clusters, Cloud Run services redundantly across regions, Cloud Load Balancing to route traffic to healthy instances; Cloud Storage multi-regional buckets for data; asynchronous checkpointing in distributed training to resume after failures; Pathways for resilient and elastic training.
- **Proactive monitoring**: collect AI and ML metrics (latency, throughput, GPU utilization) and model performance degradation metrics such as model and data drift with Monitoring and Model Monitoring on Gemini Enterprise Agent Platform. Health checks can trigger replacing faulty nodes, deploying more capacity, or automatically triggering continuous retraining or fine-tuning with updated data.
- **SRE practices**: implement service level objectives (SLOs); alerts on error budget loss and burn rate are early indicators of reliability problems.

## Options / Props

| Interface need | Choice named in the source |
|----------------|----------------------------|
| Universal access | HTTP REST APIs with JSON |
| High-performance internal service calls | gRPC with Protocol Buffers |
| Large datasets, live audio or video | gRPC streaming (on GKE) |
| External API entry point | API Gateway |
| API development on GKE and Cloud Run | Cloud Endpoints |
| Enterprise-scale, generative AI APIs | Apigee |

## Notes

- Model Monitoring scope: the Model Monitoring documentation (https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/overview, retrieved 2026-11-30) states that "Model Monitoring lets you run monitoring jobs as needed or on a regular schedule to track the quality of your tabular models" and that "Model Monitoring v2 is in Preview" (v1 is generally available). Do not assume that Model Monitoring v2 is generally available or that it covers non-tabular or generative models; for generative AI, use the Gen AI evaluation service and Cloud Monitoring metrics. Model Monitoring is covered by gcp-agent-platform-ml.
- API Gateway is covered by `gcp-api-management` (planned) and Apigee by `gcp-apigee` (planned); ADK and Agent Runtime by `gcp-agent-platform`; GKE by `gcp-gke`; Cloud Run by `gcp-run`.
- The table in Options / Props summarizes the source's prose; the source has no such table.
- Source: https://docs.cloud.google.com/architecture/framework/perspectives/ai-ml/reliability (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: the source says "Ensure data redundancy by using Cloud Storage multi-regional buckets"; the Cloud Storage documentation (https://docs.cloud.google.com/storage/docs/locations, retrieved 2026-11-30) states that multi-region and dual-region buckets use asynchronous cross-region redundancy, and the Cloud Storage data protection documentation (https://docs.cloud.google.com/storage/docs/protection-backup-recovery-overview, retrieved 2026-11-30) states that turbo replication on a dual-region gives an RPO of 15 minutes. An implementer must not assume zero data loss across regions and must enable turbo replication on a dual-region where a short RPO is required. Cloud Storage is covered by gcp-storage.

## Related

- [reliability-scalable-infrastructure.md](./reliability-scalable-infrastructure.md)
- [reliability-mlops.md](./reliability-mlops.md)
- [reliability-governance-observability.md](./reliability-governance-observability.md)
