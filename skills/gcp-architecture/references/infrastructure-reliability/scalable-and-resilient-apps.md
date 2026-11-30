---
source: https://docs.cloud.google.com/architecture/scalable-and-resilient-apps
---

# Patterns for scalable and resilient apps (goals, drivers, automation, high availability)

First part of a three-page distillation of "Patterns for scalable and resilient apps": definitions of scalability and resilience, business / development / operations drivers and constraints, the three themes of the patterns, automating infrastructure provisioning, and designing for high availability. Monitoring, scaling profile and startup time are in the next page; modular architecture, data stores, DevOps culture and validation in the third.

## Signature / Usage

### Scalability: adjusting capacity to meet demand

- Scalability is the measure of a system's ability to handle varying amounts of work by adding or removing resources. A scalable web app works well with one user or many and gracefully handles peaks and dips.
- Flexibility to adjust consumed resources is a key business driver for moving to the cloud: with proper design you reduce costs by removing under-utilized resources without compromising performance or user experience, and maintain user experience at high traffic by adding resources.
- Google Cloud helps: Compute Engine VMs and GKE clusters integrate with autoscalers driven by metrics you define; the serverless platform scales quickly from zero to high request volumes and you pay only for what you use; BigQuery, Spanner and Bigtable deliver consistent performance across massive data sizes; Cloud Monitoring provides metrics for data-driven scaling decisions.

### Resilience: designing to withstand failures

- A resilient app continues to function despite failures of system components. Resilience requires planning at all levels: infrastructure and network layout, app and data storage design, and people and culture. Improving resilience is an ongoing journey; with proper processes and culture you can also learn from failures.
- Google Cloud helps: regions and zones worldwide; Compute Engine instance groups and GKE clusters distributed across zones in a region; Compute Engine regional persistent disks synchronously replicated across zones; load-balancing options including global load balancing that directs traffic to a healthy region closest to users; serverless managed compute and database products with built-in redundancy and load balancing; Cloud Build (deploys to App Engine, Compute Engine, Cloud Run and GKE); Cloud Monitoring.

### Drivers and constraints

- Business drivers: optimize costs and resource consumption; minimize app downtime; ensure demand can be met during high usage; improve quality and availability of service; maintain user experience and trust during outages; increase flexibility and agility for changing market demands.
- Development drivers: minimize time spent investigating failures; increase time developing new features; minimize repetitive toil through automation; build apps using the latest industry patterns and practices.
- Operations drivers: reduce the frequency of failures requiring human intervention; increase the ability to recover automatically; minimize repetitive toil through automation; minimize the impact of the failure of any particular component.
- Constraints (ensure design decisions do not introduce or contribute to them): dependencies on hardware or software that are difficult to scale; difficult to operate in a high-availability configuration; dependencies between apps; licensing restrictions; lack of skills or experience in development and operations teams; organizational resistance to automation.
- Relative importance varies by app type, user profile, and the scale and maturity of the organization.

### Three themes of the patterns

- Automation: automating infrastructure provisioning, testing and app deployments increases consistency and speed and minimizes human error.
- Loose coupling: treat the system as a collection of loosely coupled, independent components, covering how resources are physically distributed, how the app is architected and how storage is designed.
- Data-driven design: collect metrics to understand app behavior; decisions on when to scale or whether a service is unhealthy must be based on data; metrics and logs should be core features.

### Automate your infrastructure provisioning

- Treat your infrastructure as code (IaC): handle provisioning and configuration like application code, stored in source control so it is discoverable, versioned and auditable, and use CI/CD pipelines to test and deploy configuration changes automatically. Removing manual steps minimizes human error and improves consistency and reproducibility, increasing resilience. Tools named: Infrastructure Manager; Config Connector (manage resources with Kubernetes techniques and workflows); Terraform, Chef and Puppet are supported.
- Create immutable infrastructure: resources are never modified after deployment. To update a VM, Kubernetes cluster or firewall rule, update its configuration in the source repository, test and validate, then fully redeploy using the new configuration ("rather than tweaking resources, you re-create them"). This leads to more predictable deployments and rollbacks and mitigates configuration drift and snowflake servers.

### Design for high availability

- Availability is the fraction of time that a service is usable, often a key indicator of overall service health. Highly available architectures maximize availability, typically by redundantly deploying components; in simplest terms: distributing compute resources, load balancing and replicating data.
- Physically distribute resources: where you deploy across regions and zones affects availability, latency and other properties. Redundancy (duplicating components) is typically achieved by deploying to multiple zones or even multiple regions, so the service better withstands disruptions in a zone or region; "certain events are unpredictable and it's best to be prepared". Compute Engine managed instance groups distribute VM instances across zones in a region and manage them as a unit; regional persistent disks automatically replicate data to two zones in a region; GKE regional clusters distribute control plane components, nodes and pods across zones, so you can continue to access the control plane during an outage involving one or more (but not all) zones.
- Favor managed services: instead of installing and operating each part of the stack, consume it as a service (for example Cloud SQL instead of MySQL on VMs gives an availability SLA and Google-managed replication, backups and infrastructure), spending less time on infrastructure and more on improving app reliability. Many managed compute, database and storage services offer built-in redundancy with a regional model (infrastructure in a specific region, redundantly available across all zones; if a zone becomes unavailable the app or data is served from another zone). Certain database and storage services also offer multi-regional availability, which can withstand the loss of an entire region, "but typically at the cost of higher latency".
- Load-balance at each tier: load balancing distributes traffic so individual resources are not overloaded while others sit idle; most load balancers provide health checking so traffic is not routed to unhealthy or unavailable resources. Choose the load balancer type depending on the type, source and other aspects of the traffic (Compute Engine or GKE); App Engine and Cloud Run load-balance automatically. Also use load balancers between services or tiers: Google Cloud provides internal layer 4 and layer 7 load balancing. The source's example: an external load balancer distributing global traffic across `us-central1` and `asia-east1`, with internal load balancing from the web tier to the internal tier within each region.

## Options / Props

### Drivers

| Area | Drivers |
| --- | --- |
| Business | Cost and resource optimization; minimal downtime; meet peak demand; quality and availability; user trust during outages; agility |
| Development | Less failure investigation; more feature time; automation of toil; modern patterns and practices |
| Operations | Fewer failures needing humans; automatic recovery; automation of toil; limit impact of any component failure |

### Availability techniques named

| Technique | Detail |
| --- | --- |
| Managed instance groups | Distribute VMs across zones in a region, managed as a logical unit |
| Regional persistent disks | Automatically replicate data to two zones in a region |
| GKE regional clusters | Control plane components, nodes and pods across multiple zones in a region |
| Managed regional services | Built-in redundancy across zones in a region |
| Multi-regional services | Withstand loss of a region, typically with higher latency |
| Internal load balancing | Layer 4 and layer 7 between tiers |

## Notes

- Source: https://docs.cloud.google.com/architecture/scalable-and-resilient-apps (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The source page (about 900 lines) is split into three pages along its own H2 sections, each with the same `source:`; this page covers up to and including "Design for high availability".
- The tables in Options / Props summarize the source's prose; the source has no such tables.
- Product-level setup belongs to gcp-iac (Infrastructure Manager, Config Connector, Terraform), gcp-compute, gcp-gke, gcp-load-balancing and gcp-databases-relational.

## Related

- [scalable-and-resilient-apps-monitoring-and-scaling.md](./scalable-and-resilient-apps-monitoring-and-scaling.md)
- [scalable-and-resilient-apps-architecture-and-culture.md](./scalable-and-resilient-apps-architecture-and-culture.md)
- [infra-reliability-guide.md](./infra-reliability-guide.md)
