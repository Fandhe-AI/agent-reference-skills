---
source: https://docs.cloud.google.com/architecture/framework/perspectives/ai-ml/reliability
---

# AI and ML perspective: Reliability, scalable and highly available infrastructure

The reliability document of the Well-Architected Framework AI and ML perspective gives principles and recommendations to design and operate reliable AI and ML systems on Google Cloud, aligned with the reliability pillar. This page covers the overview and the first core principle; the other principles are in the sibling pages.

## Signature / Usage

### Overview

- Reliable systems are essential for customer satisfaction and business goals in both predictive ML and generative AI. Handling MLOps complexity from development to deployment and continuous improvement needs a reliability-first approach. Google Cloud offers purpose-built AI infrastructure aligned with site reliability engineering (SRE) principles.
- Core principles: (1) Ensure that infrastructure is scalable and highly available; (2) Use a modular and loosely coupled architecture; (3) Build an automated end-to-end MLOps platform; (4) Maintain trust and control through data and model governance; (5) Implement holistic observability and reliability practices.

### Ensure that ML infrastructure is scalable and highly available

Scalable architectures adapt to fluctuating loads and variations in data volume or inference requests; high availability (HA) gives resilience against component, zone, or region failures.

#### Implement automatic and dynamic scaling capabilities

Demand fluctuates with data arrival rates, training frequency, and inference traffic; scaling prevents downtime, maintains performance, and optimizes costs.

- **Data processing pipelines**: Dataflow with horizontal autoscaling, which adjusts worker count based on CPU utilization, pipeline parallelism, and pending data; autoscaling parameters are set through pipeline options at job launch.
- **Training jobs**: Gemini Enterprise Agent Platform custom training; define worker pool specs (machine type, accelerator type and number, number of worker pools). For interruption-tolerant jobs whose training code implements checkpointing, reduce cost with Spot VMs.
- **Online inference**: Agent Platform endpoints; configure minimum and maximum replica count, with "a minimum of two replicas for HA". Agent Platform adjusts replicas by traffic and autoscaling metrics such as CPU utilization and replica utilization.
- **GKE containerized workloads**: autoscale at node and Pod level. Configure the cluster autoscaler and node auto-provisioning to adjust node count by pending Pod requests (CPU, memory, GPU, Cloud TPU); use Horizontal Pod Autoscaler (HPA) with metrics like CPU and memory utilization, or custom AI/ML metrics such as GPU or Cloud TPU utilization and prediction requests per second.
- **Serverless containerized services**: Cloud Run with minimum and maximum container instances; follow the GPU best practices to autoscale GPU-enabled instances by accelerator type. Scales to zero with no requests. Usable for agents and third-party workloads such as quantized models using Ollama and LLM inference using vLLM.

#### Design for HA and fault tolerance

Build redundancy and replication so a single component failure doesn't fail the whole system.

- Distribute model-serving deployments across multiple locations for HA and low latency (real-time inference, generative AI).
- For global availability, deploy models to multiple Agent Platform endpoints across regions or use the global endpoint; use global load balancing to route traffic.
- For training on GKE or Compute Engine MIGs, monitor Xid errors and remediate: reset GPUs, reset Compute Engine instances, or trigger hardware replacement with the Google Cloud CLI report faulty host command.
- Explore fault-tolerant or elastic and resilient training: recipes using the Google Resiliency Library, or Resilient training with Pathways for Cloud TPU workloads.
- Redundancy examples: GKE regional clusters across multiple zones; Cloud Storage multi-regional or dual-region buckets for datasets and checkpoints; Spanner for globally consistent, highly available metadata storage; Cloud SQL read replicas for operational databases; RAG vector databases that are highly available and multi-zonal or multi-regional.

#### Manage resources proactively and anticipate requirements

- Plan capacity from historical monitoring data (GPU or Cloud TPU utilization, throughput) in Cloud Monitoring and Cloud Logging; analyze with BigQuery or Data Studio and forecast GPU demand from growth or new models.
- Validate capacity estimates with load testing (tools such as Apache JMeter or LoadView on serving and pipelines). Analyze behavior under stress: monitor latency, throughput, errors, and resource utilization (especially GPU and Cloud TPU); increase quotas as necessary. For generative AI serving, test under high concurrent loads to find where accelerator availability limits performance.
- Continuously monitor model queries and set up proactive alerts for agents; use the model observability dashboard for metrics such as model QPS, token throughput, and first token latencies.

#### Optimize resource availability and obtainability

- For stable 24x7 inference or training with fixed or predictable capacity, use committed use discounts (CUDs) for VMs and accelerators.
- Spot VMs and Dynamic Workload Scheduler (DWS) for GKE nodes and Compute Engine VMs: Spot VMs for fault-tolerant tasks such as evaluation and experimentation (can be preempted); DWS to manage preemption risk for high-demand accelerators. For complex batch training needing high-end GPUs to run up to seven days, use DWS Flex-Start mode; for longer workloads up to three months, use Calendar mode to reserve specific GPUs (H100 and H200) and Cloud TPU (Trillium).
- To optimize inference on GKE, run a vLLM engine that dynamically uses Cloud TPU and GPUs for fluctuating capacity and performance needs (vLLM GPU/TPU Fungibility).
- For complex resource and topology needs: Cluster Director deploys and manages accelerator groups with colocation and scheduling for multi-GPU training (A3 Ultra H200 and A4 B200), supporting GKE and Slurm clusters; Ray on Gemini Enterprise Agent Platform abstracts distributed computing infrastructure.

#### Distribute incoming traffic across multiple instances

- **Inference with varying resource needs**: GKE Inference Gateway (model-aware routing, prioritizes GPU and Cloud TPU instances for compute-intensive tasks); configure detailed health checks; use serving frameworks like vLLM or Triton for LLM metrics integrated into Monitoring through Google Cloud Managed Service for Prometheus.
- **Inference needing GPUs or Cloud TPU**: GKE custom compute classes define compute profiles with fallback policies, for example higher priority for reserved GPU or Cloud TPU instances with a fallback to cost-efficient Spot VMs.
- **Generative AI on diverse orchestration platforms**: a centralized load balancer, for example low-GPU requests to Cloud Run and GPU-intensive tasks to GKE; a service mesh with Cloud Service Mesh; consistent logging and monitoring.
- **Global load distribution**: global external Application Load Balancer with geolocation routing to the closest region and failover; regional endpoint replication in Agent Platform or GKE; Cloud CDN for static assets; monitor global traffic and latency with Monitoring.
- **Granular traffic management**: content-based routing by URL paths and headers (GPU-enabled backends for image or video models, CPU-optimized backends for text models); WebSockets or gRPC for long-running generative AI or batch requests with timeout, buffering, retry handling, and rate limiting and quotas through API Gateway or Apigee.

## Options / Props

| Need | Product or feature named |
|------|--------------------------|
| Data pipeline autoscaling | Dataflow horizontal autoscaling |
| Training autoscaling | Agent Platform custom training (worker pools); Spot VMs with checkpointing |
| Online inference autoscaling | Agent Platform endpoints (min and max replicas, minimum 2 for HA) |
| Container autoscaling | GKE cluster autoscaler, node auto-provisioning, HPA; Cloud Run |
| Accelerator obtainability | CUDs; Spot VMs; DWS Flex-Start (up to 7 days); DWS Calendar mode (up to 3 months; H100, H200, Trillium) |
| Accelerator group management | Cluster Director (GKE and Slurm); Ray on Gemini Enterprise Agent Platform |
| LLM inference routing | GKE Inference Gateway; GKE custom compute classes |

## Notes

- Source inconsistency: the source says "Automate the scaling of training jobs by using Gemini Enterprise Agent Platform custom training"; the Agent Platform API (Discovery document aiplatform v1, google-api-python-client 2.202.0) defines the custom training worker pool field replicaCount as "The number of worker replicas to use for this worker pool", with no autoscaling setting for training jobs, while the Ray on Agent Platform documentation (https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray, retrieved 2026-11-30) states that Ray cluster worker pools "support both autoscaling and manual scaling". A custom training job runs with the fixed number of replicas that you set per worker pool, and Spot VMs with checkpointing reduce cost and tolerate preemption but do not scale the job. For training that scales with demand, use a Ray cluster on Agent Platform with autoscaling worker pools, or GKE with the cluster autoscaler. The "Training autoscaling" row in Options / Props restates the source. Custom training and Ray on Agent Platform are covered by gcp-agent-platform-ml, and GKE by gcp-gke.
- Product how-to belongs to `gcp-agent-platform`, `gcp-gke`, `gcp-run`, `gcp-load-balancing`, `gcp-compute`, `gcp-data-pipelines`, `gcp-storage`, and `gcp-observability`; API Gateway is covered by `gcp-api-management` (planned) and Apigee by `gcp-apigee` (planned).
- Distilled from one official page and split into four pages along its H2 sections.
- The table in Options / Props summarizes the source's prose; the source has no such table.
- Source: https://docs.cloud.google.com/architecture/framework/perspectives/ai-ml/reliability (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: the source says to configure "Cloud SQL read replicas" "for operational databases" under redundancy; the Cloud SQL documentation (https://docs.cloud.google.com/sql/docs/postgres/replication, retrieved 2026-11-30) states that read replicas apply data changes asynchronously and cannot fail over during an outage, and that a primary can fail over only to a disaster recovery replica. An implementer must not treat read replicas as a high-availability failover target. Cloud SQL is covered by gcp-databases-relational.
- Source inconsistency: the source says to use Cloud Storage "multi-regional or dual-region buckets" for "data redundancy for datasets and checkpoints"; the Cloud Storage documentation (https://docs.cloud.google.com/storage/docs/locations, retrieved 2026-11-30) states that dual-region and multi-region buckets use asynchronous cross-region redundancy, and the Cloud Storage data protection documentation (https://docs.cloud.google.com/storage/docs/protection-backup-recovery-overview, retrieved 2026-11-30) states that turbo replication on a dual-region gives an RPO of 15 minutes. An implementer must not assume checkpoints written just before a regional outage are available in the other region and must enable turbo replication where a short RPO is required. Cloud Storage is covered by gcp-storage.
- Source inconsistency: the source says "For longer running workloads that run up to three months, use the Calendar mode to reserve specific GPUs (H100 and H200) and Cloud TPU (Trillium)"; the Compute Engine provisioning models documentation (https://docs.cloud.google.com/compute/docs/instances/provisioning-models, retrieved 2026-11-30) and the Cluster Director consumption option documentation (https://docs.cloud.google.com/cluster-director/docs/choose-consumption-option, retrieved 2026-11-30) state that calendar mode reserves capacity for up to 90 days, that TPU VMs are allocated on a best-effort basis, and that at the end of the reservation the VMs that use it are deleted regardless of termination action. An implementer must not plan a calendar-mode reservation longer than 90 days, must not assume dense allocation for TPU VMs, and must back up data before the reservation ends. Calendar mode is covered by gcp-compute.

## Related

- [reliability-modular-architecture.md](./reliability-modular-architecture.md)
- [reliability-mlops.md](./reliability-mlops.md)
- [reliability-governance-observability.md](./reliability-governance-observability.md)
