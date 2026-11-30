---
source: https://docs.cloud.google.com/architecture/framework/sustainability/optimize-resource-usage
---

# Optimize resource usage for sustainability

This principle in the sustainability pillar provides recommendations to help you optimize resource usage by workloads in Google Cloud. Every provisioned resource, from compute cycles to data storage, directly affects energy usage, water intensity, and carbon emissions, so informed choices when provisioning, managing, and using cloud resources reduce the environmental footprint.

## Signature / Usage

### Implement automated and dynamic scaling

Automated and dynamic scaling keeps resource usage optimal, preventing energy waste from idle or over-provisioned infrastructure (lower cost and lower carbon emissions).

#### Use horizontal scaling

- Horizontal scaling is the preferred technique for most cloud-first applications: add instances to distribute load instead of increasing instance size (*vertical scaling*). Example: managed instance groups (MIGs) automatically scale out a group of Compute Engine VMs.
- Horizontally scaled infrastructure is more resilient (an instance failure doesn't affect availability) and resource-efficient for applications with variable load.

#### Configure appropriate scaling policies

- Configure autoscaling based on workload requirements; define custom metrics and thresholds specific to application behavior.
- Instead of relying solely on CPU utilization, consider queue depth for asynchronous tasks, request latency, and custom application metrics.
- Define clear scaling policies to prevent frequent, unnecessary scaling (*flapping*). For GKE workloads, configure an appropriate cluster autoscaling policy.

#### Combine reactive and proactive scaling

- Reactive scaling responds to real-time load changes; suitable for applications with unpredictable spikes.
- Proactive scaling suits predictable patterns (fixed daily business hours, weekly reports generation): use scheduled autoscaling to pre-provision resources for an anticipated load, which prevents a scramble for resources and ensures smoother user experience with higher efficiency. It also helps plan for known spikes such as major sales events and focused marketing efforts.
- Google Cloud managed services and features like GKE Autopilot, Cloud Run, and MIGs automatically manage proactive scaling by learning from your workload patterns. By default, a Cloud Run service that receives no traffic scales to zero instances.

#### Design stateless applications

- For horizontal scaling, components should be stateless: a specific user's session or data isn't tied to a single compute instance. Store session state outside the instance (for example in Memorystore for Redis) so any instance can handle requests from any user.

### Use scheduling and batches

Batch processing is ideal for large-scale, non-urgent workloads and helps optimize for energy efficiency and cost.

- **Schedule for low carbon intensity**: run batch jobs in low-carbon regions and when the local grid has a high percentage of clean energy. Use the Carbon Footprint report to identify the least carbon-intensive times of day for a region.
- **Use Spot VMs for noncritical workloads**: Spot VMs use unused Compute Engine capacity at a steep discount; they can be preempted, but they provide a cost-effective way to process large datasets without the need for dedicated, always-on resources, and are ideal for non-critical, fault-tolerant batch jobs.
- **Consolidate and parallelize jobs**: group similar jobs into a single large batch to reduce start-up and shutdown overhead; run high-volume workloads on services like Batch, which automatically provisions and manages the infrastructure.
- **Use managed services**: Batch and Dataflow automatically handle provisioning, scheduling, and monitoring. For example, Dataflow automatically scales the number of workers based on data volume, so you don't pay for idle resources.

### Match VM machine families to workload requirements

Choose machine families (groups of Compute Engine machine types optimized for different workloads) by workload requirements; see the table below.

### Upgrade to the latest machine types

- Newer machine types are often designed to be more energy-efficient and provide higher performance per watt, so VMs may complete the same work with lower power consumption.
- Chip-architecture advances: **specialized cores** (dedicated cores for vector operations or integrated AI accelerators complete offloaded tasks more efficiently with less energy) and **improved power management** (dynamic voltage and frequency adjustment; low-power states when idle).
- Benefits: **higher performance per watt** (the source cites C4 VMs at 40% higher price-performance than C3 VMs for the same energy consumption, and the C4A processor at 60% higher energy-efficiency over comparable x86 processors); **lower total energy consumption** (particularly for short-lived, compute-intensive workloads like batch jobs and ML model training); **optimal resource utilization** (the latest machine types are often better suited for modern software and more compatible with advanced cloud platform features, which reduces over-provisioning and helps ensure every watt is used productively). These performance capabilities let you complete tasks faster or use fewer instances for the same load.

### Deploy containerized applications

Container-based, fully managed services such as GKE and Cloud Run help optimize resource utilization and automate resource management.

#### Leverage the scale-to-zero capability of Cloud Run

- Cloud Run automatically scales instances to zero when there is no incoming traffic for a service or when a job is completed, eliminating idle-infrastructure energy consumption; resources are powered only when they actively process requests. Highly effective for intermittent or event-driven workloads.
- For AI workloads, GPUs with Cloud Run let you consume and pay for GPUs only when used.

#### Automate resource optimization using GKE

GKE is a container orchestration platform, which ensures that applications use only the resources that they need. GKE provides these techniques:

- **Bin packing**: GKE Autopilot packs multiple containers on available nodes, maximizing node utilization and reducing idle or underutilized nodes.
- **Horizontal Pod autoscaling (HPA)**: adjusts the number of Pods by predefined metrics such as CPU usage or custom application-specific metrics; adds Pods for a traffic spike and reduces them when it subsides.
- **Vertical Pod autoscaling (VPA)**: automatically adjusts CPU and memory allocations and limits for individual containers so none is allocated more than it needs.
- **GKE multidimensional Pod autoscaling**: configure HPA and VPA simultaneously to optimize both the number and size of Pods.
- **Topology-Aware Scheduling (TAS)**: places Pods for AI and ML workloads based on the physical structure of data center infrastructure to minimize network hops, reducing communication latency and energy consumption.

### Configure carbon-aware scheduling

- Google shifts its own workloads to locations and times that provide the cleanest electricity, and repurposes ("harvests") older equipment. The same strategy can be used for containerized workloads.
- It requires real-time information about the energy mix powering a region's data centers, available in machine-readable form from the `region-carbon-info` GitHub repository or a BigQuery public dataset. The hourly grid mix and carbon intensity data used to calculate the Google annual carbon dataset is sourced from Electricity Maps.
- **Geographical shifting**: schedule workloads in regions that use a higher proportion of renewable energy sources.
- **Temporal shifting**: run non-critical, flexible workloads like batch processing during off-peak hours or when renewable energy is most abundant.

### Architect energy-efficient disaster recovery

Pre-provisioning redundant resources in a secondary region can cause significant energy waste. Choose DR strategies that maximize utilization and minimize carbon impact without compromising recovery time objectives (RTO).

#### Optimize for cold start efficiency

- **Prioritize cold DR**: keep DR-region resources turned off or scaled to zero, eliminating the footprint of idle compute.
- **Take advantage of serverless failover**: use managed serverless services like Cloud Run for DR endpoints; Cloud Run scales to zero so the DR topology consumes no energy until traffic is diverted.
- **Automate recovery with infrastructure-as-code (IaC)**: instead of keeping the DR site running (warm), use an IaC tool like Terraform to rapidly provision environments only when needed.

#### Balance redundancy and utilization

- **Prefer active-active over active-passive**: passive-site resources are idle, wasting energy; an optimally sized active-active architecture has all provisioned resources across both regions actively serving traffic.
- **Right-size redundancy**: replicate data and services across regions only when necessary to meet high-availability or DR requirements; every additional replica increases the energy cost of persistent storage and network egress.

## Options / Props

| Machine family | Recommended for workload types | Sustainability guidance |
|---|---|---|
| General-purpose instances: These instances provide a balanced ratio of CPU to memory. | Web servers, microservices, small to medium databases, and development environments. | The E2 series is highly cost-efficient and energy-efficient due to its dynamic allocation of resources. The C4A, N4A, and Tau T2A series use Arm-based processors, which are often more energy-efficient per unit of performance for large-scale workloads. |
| Compute-optimized instances: These instances provide a high vCPU-to-memory ratio and high performance per core. | High performance computing (HPC), batch processing, gaming servers, and CPU-based data analytics. | A compute-optimized instance lets you complete CPU-intensive tasks faster, which reduces the total compute time and energy consumption of the job. |
| Memory-optimized instances: These instances are designed for workloads that require a large amount of memory. | Large in-memory databases and data warehouses, such as SAP HANA or in-memory analytics. | Memory-optimized instances enable the consolidation of memory-heavy workloads on fewer physical nodes. This consolidation reduces the total energy that's required when compared to using multiple smaller instances. High-performance memory reduces data-access latency, which can reduce the total time that the CPU spends in an active state. |
| Storage-optimized instances: These instances provide high-throughput, low-latency local SSD storage. | Data warehousing, log analytics, and SQL, NoSQL, and vector databases. | Storage-optimized instances process massive datasets locally, which helps to eliminate the energy that's used for cross-location network data egress. When you use local storage for high-IOPS tasks, you avoid over-provisioning multiple standard instances. |
| Accelerator-optimized instances: These instances are built for GPU and TPU-accelerated workloads, such as AI, ML, and HPC. | ML model training and inference, and scientific simulations. | TPUs are engineered for optimal energy efficiency. They deliver higher computations per watt. A GPU-accelerated instance like the A3 series with NVIDIA H100 GPUs can be significantly more energy-efficient for training large models than a CPU-only alternative. Although a GPU-accelerated instance has higher nominal power usage, the task is completed much faster. |

## Notes

- Source inconsistency: the source says GKE Autopilot and Cloud Run "automatically manage proactive scaling by learning from your workload patterns". The Cloud Run documentation (https://docs.cloud.google.com/run/docs/about-instance-autoscaling, retrieved 2026-11-30) states that "Metrics-based scaling automatically adjusts the number of instances based on the average CPU utilization and the average request concurrency scaling drivers", and the GKE documentation (https://docs.cloud.google.com/kubernetes-engine/docs/concepts/horizontalpodautoscaler, retrieved 2026-11-30) states that the horizontal Pod autoscaler works by "automatically increasing or decreasing the number of Pods in response to the workload's CPU or memory consumption, or in response to custom metrics". Both react to current metrics; neither documents learning from load history. Before a known peak, raise the Cloud Run minimum instances or the HPA minimum replicas yourself. Only Compute Engine MIGs offer predictive autoscaling (see the MIG note below). Cloud Run is covered by gcp-run; GKE by gcp-gke.
- Source inconsistency: the source says to "use the Carbon Footprint report" to identify "the least carbon-intensive times of day for a region" and describes the region-carbon-info data as "real time" information. The Carbon Footprint documentation (https://docs.cloud.google.com/carbon-footprint/docs/view-carbon-data, retrieved 2026-11-30) states that "It can take up to 21 days for data of the previous month to become available" and shows emissions by month, region, project, and product. The region carbon page (https://cloud.google.com/sustainability/region-carbon, retrieved 2026-11-30) states that "We aggregate the available average hourly CFE percentage for each Google Cloud region for the year", and the region-carbon-info repository (https://github.com/GoogleCloudPlatform/region-carbon-info, retrieved 2026-11-30) publishes yearly files (`data/yearly/2025.csv`). Use these monthly and yearly figures for reporting and for choosing regions. To choose a time of day, you need a separate hourly or forecast grid-carbon data source; neither Google source provides one.
- Product how-to belongs to `gcp-compute`, `gcp-run`, `gcp-gke`, and `gcp-data-pipelines` (Dataflow).
- Links named by the source: Compute Engine autoscaler https://docs.cloud.google.com/compute/docs/autoscaler ; Carbon Footprint report https://docs.cloud.google.com/carbon-footprint/docs/view-carbon-data ; Spot VMs https://docs.cloud.google.com/compute/docs/instances/spot ; Batch https://docs.cloud.google.com/batch/docs/get-started ; Dataflow horizontal autoscaling https://docs.cloud.google.com/dataflow/docs/horizontal-autoscaling ; machine families https://docs.cloud.google.com/compute/docs/machine-resource ; GPUs with Cloud Run https://docs.cloud.google.com/run/docs/configuring/services/gpu ; GKE multidimensional Pod autoscaling https://docs.cloud.google.com/kubernetes-engine/docs/how-to/multidimensional-pod-autoscaling ; TAS https://docs.cloud.google.com/ai-hypercomputer/docs/workloads/schedule-gke-workloads-tas ; region-carbon-info https://github.com/GoogleCloudPlatform/region-carbon-info
- Source: https://docs.cloud.google.com/architecture/framework/sustainability/optimize-resource-usage (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: the source says "automatically manage proactive scaling by learning from your workload patterns"; the Compute Engine predictive autoscaling documentation (https://docs.cloud.google.com/compute/docs/autoscaler/predictive-autoscaling, retrieved 2026-11-30) states that predictive autoscaling for a MIG is disabled by default (the predictive method must be set to optimize-availability), works only with CPU utilization as the scaling metric, and needs 3 days of CPU-based autoscaling history before it predicts. An implementer must enable predictive autoscaling explicitly and must not assume that a MIG learns its load pattern on its own. Compute Engine MIGs are covered by gcp-compute.

## Related

- [sustainability.md](./sustainability.md)
- [low-carbon-regions.md](./low-carbon-regions.md)
- [optimize-storage.md](./optimize-storage.md)
- [energy-efficient-software.md](./energy-efficient-software.md)
