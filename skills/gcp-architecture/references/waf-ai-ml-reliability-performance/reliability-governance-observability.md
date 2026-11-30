---
source: https://docs.cloud.google.com/architecture/framework/perspectives/ai-ml/reliability
---

# AI and ML perspective: Reliability, governance and observability

Fourth and fifth core principles of the AI and ML perspective reliability document: maintain trust and control through data and model governance, and implement holistic AI and ML observability and reliability practices.

## Signature / Usage

### Maintain trust and control through data and model governance

AI outputs might be inaccurate, biased, or outdated, which erodes trust and can cause harm. Comprehensive traceability, strong access control, automated validation, and transparent practices help keep outputs reliable, trustworthy, and in line with ethics standards.

#### Establish data and model catalogs for traceability

- Keep a centralized record of data and model versions as the single source of truth for all artifacts, from raw data sources and processed datasets to trained model versions and deployed endpoints.
- Build an enterprise-wide catalog of data assets with Knowledge Catalog, integrated with BigQuery, Cloud Storage, and Pub/Sub for automatic discovery and inventory.
- Store data in Cloud Storage multi-region or dual-region buckets (redundantly stored across at least two separate geographic locations).
- Tag and annotate datasets with business metadata, ownership, sensitivity levels, and lineage details (for example link a processed dataset to its raw source and creating pipeline).
- Use Model Registry as the central repository of model versions, linked to metadata: training parameters; evaluation metrics from validation pipelines; the dataset version used for training, with lineage traced back to the Knowledge Catalog entry; the code version that produced the dataset; details about the framework or foundation model.
- Before importing a model into Model Registry, store artifacts (model files, pretrained weights) in a service like Cloud Storage; store custom container images in a secure repository like Artifact Registry.
- Automate registration and updates in catalogs within MLOps pipelines for end-to-end traceability from raw data to prediction; this supports debugging, compliance with data usage policies, and understanding the impact of changes.
- For generative AI and foundation models, the catalog must also track the specific foundation model used, fine-tuning parameters, and evaluation results specific to quality and safety of generated output.

#### Implement robust access controls and audit trails

- Implement strict access controls and detailed audit trails across all components. Define granular IAM permissions for users, groups, and service accounts; follow the principle of least privilege rigorously (for example a training service account needs read access to training data and write access for model artifacts, but might not need write access to production serving endpoints).
- Apply IAM policies consistently to: Cloud Storage buckets with sensitive data or model artifacts; BigQuery datasets; Agent Platform resources (model repositories, endpoints, pipelines, Feature Store resources); compute resources such as GKE clusters and Cloud Run services.
- Enable Cloud Audit Logs for all Google Cloud services used; capture API calls, data access events, and configuration changes; monitor for suspicious activity, unauthorized access attempts, or unexpected modifications to critical data or model assets.
- Stream audit logs to Logging for real-time analysis, alerting, and visualization; export to BigQuery for cost-effective long-term storage and retrospective security analysis or compliance audits; integrate with SIEM systems; regularly review access policies and audit trails.
- For sensitive data such as PII in training or inference, use Sensitive Data Protection checks within pipelines or on data storage.
- For generative AI and agentic solutions, audit trails help track who accessed specific models or tools, what data was used for fine-tuning or prompting, and what queries were sent to production endpoints.

#### Address bias, transparency, and explainability

- Identify and mitigate bias throughout the MLOps lifecycle: analyze training data for skew in feature distributions across demographic groups or sensitive attributes; evaluate overall performance and performance across predefined slices of data to find disparate performance affecting subgroups.
- For tabular models on Agent Platform endpoints, generate feature attributions; use model-agnostic tools like the What-If Tool (integrates with TensorBoard) to explore behavior and potential biases.
- Integrate explainability into monitoring dashboards; where understanding reasoning matters for trust or decisions, provide explainability data directly to end users.
- For complex models like LLMs, explain the process an agent followed, such as through trace logs (relatively challenging for such models, but still vital). In RAG applications, provide citations for retrieved information; prompt engineering can guide the model to explain or show reasoning steps.
- Detect shifts in model behavior or outputs that might indicate emerging bias or unfairness with continuous production monitoring; document model limitations, intended use cases, and known potential biases in the model's metadata in Model Registry.

### Implement holistic AI and ML observability and reliability practices

Holistic observability covers infrastructure, application code, data, and model behavior. To achieve it: adopt SRE principles, define clear reliability goals, track metrics across system layers, and use insights for continuous improvement and proactive management.

#### Establish reliability goals and business metrics

- Identify the KPIs the system affects (for example revenue influenced by AI recommendations, customer churn predicted or mitigated, user engagement and conversion driven by generative AI features) and define technical reliability metrics for each.
- Example KPI "customer satisfaction with a conversational AI assistant": success rate of user requests; response latency (time to first token (TTFT) and token streaming for LLMs); rate of irrelevant or harmful responses; rate of successful task completion by the agent.
- Training reliability metrics can include model FLOPS utilization (MFU), iterations per second, tokens per second, and tokens per device.
- Adopt the SRE approach: define SLOs that quantify acceptable reliability and performance from the user's perspective. Example SLO targets in the source: 99.9% of API calls must return a successful response; 95th percentile inference latency must be below 300 ms; TTFT must be below 500 ms for 99% of requests; rate of harmful output must be below 0.1%.

#### Monitor infrastructure and application performance

- Track CPU, GPU, and Cloud TPU usage, memory, network throughput and latency, and disk I/O, for managed environments (Agent Platform training and serving) and self-managed resources (GKE nodes, Cloud Run instances).
- Monitor the four golden signals: **Latency** (time to respond), **Traffic** (volume of requests or workload), **Error rate** (rate of failed requests or operations), **Saturation** (utilization of critical resources like CPU, memory, and GPU or Cloud TPU accelerators, indicating how close the system is to its capacity limits).
- Techniques: Monitoring (pre-built and custom dashboards; vLLM and NVIDIA Triton Inference Server metrics via Google Cloud Managed Service for Prometheus; dashboards and alerts for metrics Agent Platform exports); Logging for detailed logs; Cloud Trace to pinpoint latency across distributed microservices and Agent Conversation interactions; Cloud Profiler for bottlenecks within function blocks; NVIDIA Data Center GPU Manager (DCGM) for per-process GPU utilization, memory usage, and temperature.

#### Implement data and model observability

- Monitor data ingestion rates, processed volumes, and transformation latencies (for example with Dataflow) and job success and failure rates in MLOps pipelines, including Agent Platform Pipelines.
- Assess data quality continuously, using Knowledge Catalog: accuracy (validate against ground truth or track outlier detection rates); freshness (age of data and update frequency against SLAs); completeness (null-value percentages and required field-fill rates); validity and consistency (schema-adherence and duplication checks). Detect anomalies with Monitoring alerting and clear data lineage.
- For RAG systems, examine relevance of retrieved context and groundedness (attribution to source) of responses; monitor the throughput of vector database queries.
- Model observability metrics: input-output token counts and model-specific error rates such as hallucination or query resolution failures (use Model Monitoring on Agent Platform); monitor toxicity scores of output and user-feedback ratings; automate assessment of outputs against defined criteria with the Gen AI evaluation service; monitor for data and concept drift with comprehensive error-rate metrics.
- Track model metrics with TensorBoard or MLflow; profile models on Cloud TPU VMs or use NVIDIA Nsight for deep analysis.

## Options / Props

| Golden signal | Meaning in the source |
|---------------|-----------------------|
| Latency | Time to respond to requests |
| Traffic | Volume of requests or workload |
| Error rate | Rate of failed requests or operations |
| Saturation | Utilization of critical resources, closeness to capacity limits |

| Example SLO target |
|--------------------|
| 99.9% of API calls must return a successful response |
| 95th percentile inference latency must be below 300 ms |
| TTFT must be below 500 ms for 99% of requests |
| Rate of harmful output must be below 0.1% |

## Notes

- Source inconsistency: the source says to track input-output token counts and model-specific error rates "such as hallucination or query resolution failures" with Model Monitoring on Agent Platform; the Model Monitoring documentation (https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/overview, retrieved 2026-11-30) states that "Model Monitoring lets you run monitoring jobs as needed or on a regular schedule to track the quality of your tabular models", that "Model Monitoring v2 is in Preview", and that v1 supports feature skew and drift detection for categorical and numerical features. Do not rely on Model Monitoring for token counts or hallucination rates of generative models; use the Gen AI evaluation service for output quality, and Cloud Logging and Cloud Monitoring (including the built-in model metrics) for token counts and error rates. Model Monitoring is covered by gcp-agent-platform-ml, and the Gen AI evaluation service by gcp-agent-platform.
- Product how-to belongs to `gcp-security` and `gcp-foundation` (IAM, audit logs), `gcp-security-compliance`, `gcp-agent-platform-ml` (Model Registry, Model Monitoring), and `gcp-observability`.
- The tables in Options / Props summarize the source's prose; the source has no such tables.
- Source: https://docs.cloud.google.com/architecture/framework/perspectives/ai-ml/reliability (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: the source says "stored redundantly across at least two separate geographic locations" and that this redundancy "provides built-in resilience against regional outages"; the Cloud Storage documentation (https://docs.cloud.google.com/storage/docs/locations, retrieved 2026-11-30) states that dual-region and multi-region buckets use asynchronous cross-region redundancy, and the Cloud Storage data protection documentation (https://docs.cloud.google.com/storage/docs/protection-backup-recovery-overview, retrieved 2026-11-30) states that turbo replication on a dual-region gives an RPO of 15 minutes. An implementer must not assume zero data loss on a regional outage and must enable turbo replication on a dual-region where a short RPO is required. Cloud Storage is covered by gcp-storage.
- Explainable AI: Vertex Explainable AI is deprecated as of March 16, 2026, and access to it will no longer be available on or after March 16, 2027 (https://docs.cloud.google.com/vertex-ai/docs/explainable-ai/overview, retrieved 2026-11-30).

## Related

- [reliability-scalable-infrastructure.md](./reliability-scalable-infrastructure.md)
- [reliability-modular-architecture.md](./reliability-modular-architecture.md)
- [reliability-mlops.md](./reliability-mlops.md)
