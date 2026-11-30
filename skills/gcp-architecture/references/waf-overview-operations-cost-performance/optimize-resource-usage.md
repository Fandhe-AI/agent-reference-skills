---
source: https://docs.cloud.google.com/architecture/framework/cost-optimization/optimize-resource-usage
---

# Optimize resource usage

This cost optimization principle helps plan and provision resources to match the requirements and consumption patterns of cloud workloads. Understanding workloads' resource requirements and load patterns is the basis for a well-defined cost model that lets you forecast TCO and identify cost drivers, control spending, avoid overprovisioning, and keep resources aligned with dynamic needs.

## Signature / Usage

### Choose environment-specific resources

Each deployment environment has different requirements for availability, reliability, and scalability. The requirements below are examples; they "aren't exhaustive or prescriptive".

- Production: high availability, predictable performance, operational stability, and security with robust resources.
- Development and testing: cost efficiency, flexible infrastructure with burstable capacity, and ephemeral infrastructure when data persistence isn't necessary.
- Other environments (like staging and QA): tailored resource allocation based on environment-specific requirements.

### Choose workload-specific resources

Align resource choices with the requirements of each workload (for example, a stateless application might not require the same availability or reliability as a stateful backend). Examples are not exhaustive or prescriptive.

- Benchmark and profile workloads (some are developed to take advantage of processor instruction sets, others are not); categorize workloads and make workload-specific resource choices, such as appropriate machine families for Compute Engine VMs.
- For mission-critical workloads serving globally distributed users, consider Spanner, which removes the need for complex database deployments by ensuring reliability and consistency of data in all regions.
- For workloads with fluctuating load, use autoscaling so you don't incur costs when load is low yet maintain capacity for current load. It can be configured for Compute Engine VMs, GKE clusters, and Cloud Run; configure maximum scaling limits to keep costs within specified budgets.

### Select regions based on cost requirements

- Evaluate available regions against cost objectives. The lowest-cost region might not offer optimal latency or meet sustainability requirements.
- Use the Google Cloud Region Picker to understand trade-offs between cost, sustainability, latency, and other factors.

### Use built-in cost optimization options

- Compute Engine: autoscaling; custom machine types matching workload requirements; Spot VMs for non-critical or fault-tolerant workloads; in development environments, limit VM run time or suspend or stop VMs when not needed.
- GKE: cluster autoscaler; node auto-provisioning (automatically creates and manages node pools based on workload requirements).
- Cloud Storage: Object Lifecycle Management (transition data to lower-cost storage classes by age or access patterns); Autoclass (dynamically moves data to the most cost-effective storage class based on usage).
- BigQuery: capacity-based pricing for steady-state workloads; partitioning and clustering to optimize query performance and costs.
- Google Cloud VMware Engine: cost-optimization strategies like CUDs, optimizing storage consumption, and rightsizing ESXi clusters.

### Optimize resource sharing

Deploy multiple applications or services on the same infrastructure while still meeting their security and other requirements. For example, in development and testing use the same infrastructure to test all components; in production, "deploy each component on a separate set of resources to limit the extent of impact in case of incidents".

- Use a single Cloud SQL instance for multiple non-production environments.
- Enable multiple development teams to share a GKE cluster with the fleet team management feature and appropriate access controls.
- Use GKE Autopilot to take advantage of cost-optimization techniques like bin packing and autoscaling that GKE implements by default.
- For AI and ML workloads, save GPU costs with GPU-sharing strategies like multi-instance GPUs, time-sharing GPUs, and NVIDIA MPS.

### Develop and maintain reference architectures

- Maintain a repository of reference architectures tailored to deployment environments and workload types; a team like a Cloud Center of Excellence (CCoE) can manage them centrally.
- Project teams choose suitable blueprints based on clearly defined criteria; for unique requirements, the project team and central architecture team collaborate on new reference architectures and share them across the organization.
- Review the reference architectures Google provides in the Architecture Center; they incorporate best practices for resource selection, sizing, configuration, and deployment.

### Enforce cost discipline by using organization policies

Consider organization policies to limit the Google Cloud locations and products team members can use, so teams adhere to cost-effective solutions and provision in locations aligned with cost goals.

### Estimate realistic budgets and set financial boundaries

- Develop detailed budgets for each project, workload, and environment, covering infrastructure costs, software licenses, personnel, and anticipated growth; establish clear spending limits or thresholds and monitor regularly. Proactive quota alerts help identify potential cost overruns early.
- Use quotas and limits to prevent unexpected spikes in spending:
  - Project-level quotas: spending limits or resource quotas at the project level.
  - Service-specific quotas: for services like Compute Engine or BigQuery, limiting instances, CPUs, or storage capacity.
  - Resource type-specific quotas: for Compute Engine VMs, Cloud Storage buckets, Cloud Run instances, GKE nodes.
  - Quota alerts: notifications when project-level quota usage reaches a percentage of the maximum value.
- Using quotas and limits together with budgeting and monitoring creates a proactive and multi-layered approach to cost control.
- "These cost controls are not permanent or rigid": review them regularly and adjust them to include new technologies and best practices.

## Options / Props

### Workload types and resource options

| Workload type | Requirements | Resource options |
| --- | --- | --- |
| Mission-critical | Continuous availability, robust security, and high performance | Premium resources and managed services like Spanner for high availability and global consistency of data |
| Non-critical | Cost-efficient and autoscaling infrastructure | Resources with basic features and ephemeral resources like Spot VMs |
| Event-driven | Dynamic scaling based on the current demand for capacity and performance | Serverless services like Cloud Run and Cloud Run functions |
| Experimental | Low cost and flexible environment for rapid development, iteration, testing, and innovation | Resources with basic features, ephemeral resources like Spot VMs, and sandbox environments with defined spending limits |

### Built-in cost optimization features

| Product | Features named |
| --- | --- |
| Compute Engine | autoscaling, custom machine types, Spot VMs, limit run time, suspend, stop |
| GKE | cluster autoscaler, node auto-provisioning |
| Cloud Storage | Object Lifecycle Management, Autoclass |
| BigQuery | capacity-based pricing, partitioning, clustering |
| Google Cloud VMware Engine | CUDs, storage consumption optimization, ESXi cluster rightsizing |

## Notes

- Source inconsistency: the source says to transition data "based on the age of data or based on access patterns by using Object Lifecycle Management". Object Lifecycle Management conditions in the Cloud Storage documentation (https://docs.cloud.google.com/storage/docs/lifecycle, retrieved 2026-11-30) include `age`, `createdBefore`, `daysSinceCustomTime`, `matchesStorageClass`, `numNewerVersions`, and size conditions, but none based on access. The Autoclass documentation (https://docs.cloud.google.com/storage/docs/autoclass, retrieved 2026-11-30) states that "The Autoclass feature automatically transitions objects in your bucket to appropriate storage classes based on each object's access pattern." Use Object Lifecycle Management for age-based transitions and Autoclass for access-based transitions. Cloud Storage is covered by gcp-storage.
- Product-level setup belongs to `gcp-compute`, `gcp-gke`, `gcp-storage`, `gcp-bigquery`, `gcp-run`, `gcp-databases-relational`, and `gcp-foundation` (organization policies, quotas). VMware Engine is covered by `gcp-hybrid-migration` (planned).
- The tables in Options / Props summarize the source's prose and definition lists; the source has no such tables.
- Source: https://docs.cloud.google.com/architecture/framework/cost-optimization/optimize-resource-usage (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [cost-optimization.md](./cost-optimization.md)
- [optimize-continuously.md](./optimize-continuously.md)
- [foster-culture-cost-awareness.md](./foster-culture-cost-awareness.md)
