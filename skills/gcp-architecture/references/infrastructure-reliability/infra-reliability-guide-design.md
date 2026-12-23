---
source: https://docs.cloud.google.com/architecture/infra-reliability-guide/design
---

# Design reliable infrastructure in Google Cloud

Deployment guidance and example architectures that protect workloads against failures at the resource, zone and region level: avoiding single points of failure, choosing among single-zone, multi-zone and multi-region (regional or global load balancing) deployments, with aggregate availability calculations and outage effects.

## Signature / Usage

### Target availability

- Google Cloud infrastructure supports target availability levels of 99.9% for a single-zone deployment, 99.99% for a multi-zone deployment and 99.999% for a multi-region deployment.

### Avoid single points of failure

- Applications consist of interdependent components grouped into tiers (for example web tier with load balancer and web servers, application tier with a cluster of application servers, data tier for persistence). If any component depends on a single infrastructure resource, its failure can affect the entire stack: a single point of failure (SPOF). Example: an application tier on a single VM that crashes makes the whole stack effectively unavailable.
- In the source's example (one load balancer, two web servers, one application server, one database) the load balancer, application server and database are SPOFs. To remove SPOFs, distribute resources across locations and deploy redundant resources.
- Note on global load balancers: "You might allow a Google Cloud global load balancer as a SPOF in your design because of the stringent controls, redundancies, and defense-in-depth measures that Google implements to prevent global outages." To reduce the risk, manage changes to the load balancer carefully. For failover strategies, see "Global external Application Load Balancer failover overview": https://docs.cloud.google.com/load-balancing/docs/https/global-applb-failover-overview

### Distribute resources and create redundancy

- Choose the deployment architecture by reliability requirements (see the table below).
- Cost, latency and operational considerations: a distributed architecture provisions and manages more resources, has more cross-location network traffic and stores and replicates more data, so cost and operational complexity are higher. For business-critical applications the availability advantage might outweigh them. For applications that are not business-critical, the high availability might not be essential; some have more important requirements than availability (for example batch computing needs low-latency, high-bandwidth connections between VMs, so a single-zone architecture might suit and reduce data transfer costs).

### Deployment architectures

- The source presents four options: single-zone deployment, multi-zone deployment, multi-region deployment with regional load balancing, and multi-region deployment with global load balancing.

### Single-zone deployment

- Components: a regional external Application Load Balancer; a zonal MIG (two Compute Engine VMs, each a web server) as its backend; a regional internal passthrough Network Load Balancer between web and application servers; a second zonal MIG (two VMs, application servers) as the internal load balancer backend; a Cloud SQL database instance (Enterprise edition) replicated manually to a second Cloud SQL database instance in the same zone.
- Aggregate availability of the SLA-backed tiers: 0.9999 x 0.999 x 0.9999 x 0.999 = 99.78%; estimated maximum monthly downtime approximately 1 hour and 35 minutes.
- The overall stack has no end-to-end SLA, because single-zone Cloud SQL instances are excluded from the Cloud SQL uptime SLA (the 99.95% SLA applies only to a multi-zone HA configuration). Also consider the internal design of the application and the DevOps processes and tools.
- Outages: if each tier has at least one functioning component with adequate capacity, the application can process requests (a failed web server: the load balancer uses the others; a crashed VM: the MIG creates a new VM automatically). If the database crashes, you must manually fail over to the second database instance and update the application server instances to connect to the new primary database. A zone or region outage affects the VMs and Cloud SQL instances. A zone outage does not affect the regional load balancer, but the load balancer cannot distribute traffic because no backends are available. Wait for Google to resolve the outage and verify that the application works as expected.

### Multi-zone deployment

- Provision multiple instances of zonal resources across two or more zones; for services that support region-scoped resources (such as Cloud Storage buckets) deploy regional resources.
- Components: a regional external Application Load Balancer; a regional MIG (two VMs in different zones, web servers) as its backend; a regional internal passthrough Network Load Balancer; a second regional MIG (two VMs in different zones, application servers); a Cloud SQL instance (Enterprise edition) configured for HA in an active-passive configuration across two zones (the primary replicates synchronously to a standby in the second zone, with automatic failover).
- Aggregate availability: 0.9999 x 0.9999 x 0.9999 x 0.9999 x 0.9995 = 99.91%; estimated maximum monthly downtime approximately 39 minutes.
- Outages: a crashed primary Cloud SQL database fails over automatically to the standby. In a zone outage the load balancer is unaffected (regional resource); individual VMs and one Cloud SQL instance might be affected, but the application stays available because the VMs are in regional MIGs (which create new VMs to maintain the configured minimum) and Cloud SQL is HA (automatic failover to the standby in the other zone). After Google resolves the outage, verify that the application runs as expected in all deployed zones and confirm failback readiness. If both zones have an outage the application is unavailable; the load balancer remains available unless a region-wide outage occurs but cannot distribute traffic; wait for Google and verify.

### Multi-region deployment with regional load balancing

- Protects against region outages by distributing resources across two or more regions.
- Components: a public Cloud DNS zone with an active-active routing policy that steers traffic to two Google Cloud regions; a regional external Application Load Balancer in each region; a regional MIG per region (two VMs in different zones, web servers) as backend; a regional internal passthrough Network Load Balancer per region; a second pair of regional MIGs (application servers); a multi-region Spanner instance (the `eur6` configuration: four read-write replicas provisioned equally across two regions in separate zones, plus a witness replica in a third region).
- Aggregate availability calculation: (1) per region excluding DNS and database: 0.9999 x 0.9999 x 0.9999 x 0.9999 = 99.96%; (2) with dual-region redundancy the theoretical availability is 1-(1-0.9996)(1-0.9996) = 99.999984%, but the actual availability is limited to the target for multi-region deployments, 99.999%; (3) including Cloud DNS and Spanner: 0.99999 x 1 x 0.99999 = 99.998%, estimated maximum monthly downtime approximately 52 seconds.
- Outages: if each tier keeps at least one functioning component with adequate capacity the application continues. A zone outage does not affect the (regional) load balancers; the multi-region Spanner configuration is resilient to zone outages. Even if both zones of a region have an outage the application remains available because an independent stack is deployed in each region; the Cloud DNS zone steers user requests exclusively to the unaffected region; the multi-region Spanner instance maintains quorum with the two remaining read-write replicas in the surviving region and the witness replica in the third region. After Google resolves the outage, verify that the application runs as expected and confirm normal failback to the recovered region. If any two of the regions have outages the application is unavailable; wait for Google and verify in all regions.
- To design Cloud DNS routing policies with regional external load balancers for multi-region resilience, see "High availability for regional external Application Load Balancers": https://docs.cloud.google.com/load-balancing/docs/https/reg-applb-ha-overview

### Multi-region deployment with global load balancing

- An active-active architecture that uses a global external Application Load Balancer (with Cloud CDN enabled) instead of regional load balancers. Each forwarding rule uses a single external IP address (no separate DNS record per region); backends are two regional MIGs; the load balancer routes requests to the region closest to the users. All other components are identical to the regional load balancing architecture.
- Note: for internal load balancing between web and application tiers you can consider cross-region internal load balancing instead of regional internal load balancers; if the application-tier MIG in a region is down, traffic from the web tier in that region goes to the application-tier MIG in the other region. This pattern matches the global deployment archetype (https://docs.cloud.google.com/architecture/deployment-archetypes/global).
- Benefits of a global load balancer: manage a single load balancer; a single anycast IP address across regions; resilient to region outages with automatic cross-region failover; features that enhance reliability: edge caching with Cloud CDN, highly durable Cloud Storage buckets as backends, Google Cloud Armor security policies.
- Risks: an incorrect configuration change might make the application unavailable (for example accidentally deleting a forwarding rule stops the load balancer receiving requests; the effect is lower with regional load balancers, since those in other regions keep working); an infrastructure outage affecting global resources might make the global load balancer unavailable. Mitigate by managing changes carefully and using defense-in-depth fallbacks where possible.
- Aggregate availability calculation: (1) per region excluding the external load balancer and database: 0.9999 x 0.9999 x 0.9999 = 99.97%; (2) theoretical 1-(1-0.9997)(1-0.9997) = 99.999991%, limited to the multi-region target of 99.999%; (3) including the global load balancer and Spanner: 0.99999 x 0.9999 x 0.99999 = 99.988%, estimated maximum monthly downtime approximately 5 minutes and 11 seconds.
- Outages: the global external Application Load Balancer is resilient to zone and region outages; internal load balancers are regional and resilient to zone outages. Even if both zones of a region have an outage, the load balancer routes requests exclusively to the unaffected region and the multi-region Spanner instance maintains quorum with the two remaining read-write replicas and the witness replica; after the outage, verify the application and confirm normal failback. If any two regions have outages the application is unavailable: the global load balancer is available but cannot distribute traffic. Wait for Google and verify in all regions.
- Additional steps for business continuity beyond multi-region deployment: capacity planning (reserve sufficient capacity in all regions, or accept the risks of emergency autoscaling) and operational practices for backup verification, DR testing, incident management, post-incident verification, and retrospectives. To protect against global load balancer outages and configuration errors, implement an automated failover or bypass strategy using Cloud DNS and regional backup load balancers (https://docs.cloud.google.com/load-balancing/docs/https/global-applb-failover-overview).

## Options / Props

### Deployment architecture by workload

| Architecture | Workload recommendation |
| --- | --- |
| Multi-region | Workloads that are business-critical and where high availability (HA) is essential, such as retail and social media applications. |
| Multi-zone | Workloads that need resilience against zone outages, but can tolerate some downtime during region outages or which must stay in a single region for policy reasons. |
| Single-zone | Workloads that can tolerate downtime or that you can redeploy to another location with minimal effort when necessary. |

### Single-zone example resources and SLAs

| Resource | SLA |
| --- | --- |
| External load balancer | 99.99% |
| Web tier: Compute Engine VMs in a single zone | 99.9% |
| Internal load balancer | 99.99% |
| Application tier: Compute Engine VMs in a single zone | 99.9% |

### Multi-zone example resources and SLAs

| Resource | SLA |
| --- | --- |
| External load balancer | 99.99% |
| Web tier: Compute Engine VMs in separate zones | 99.99% |
| Internal load balancer | 99.99% |
| Application tier: Compute Engine VMs in separate zones | 99.99% |
| Cloud SQL instance (Enterprise edition, HA configuration) | 99.95% |

### Aggregate availability results

| Deployment | Aggregate availability | Estimated maximum monthly downtime |
| --- | --- | --- |
| Single-zone (SLA-backed tiers only) | 99.78% | Approximately 1 hour and 35 minutes |
| Multi-zone | 99.91% | Approximately 39 minutes |
| Multi-region with regional load balancing | 99.998% | Approximately 52 seconds |
| Multi-region with global load balancing | 99.988% | Approximately 5 minutes and 11 seconds |

## Notes

- Source inconsistency: the source says "The MIGs automatically create replacement VMs in unaffected zones to maintain the configured minimum number of VMs" in a zone outage; the regional MIG documentation (https://docs.cloud.google.com/compute/docs/instance-groups/regional-migs, retrieved 2026-12-23) states that "Unless you configure autoscaling, the MIG doesn't add new instances or redistribute existing instances." Configure autoscaling and capacity for the loss of a zone; do not assume replacement VMs appear. Managed instance groups are covered by gcp-compute.
- Source inconsistency: the source says "The Cloud DNS zone steers user requests exclusively to the unaffected region"; the Cloud DNS documentation (https://docs.cloud.google.com/dns/docs/routing-policies-overview, retrieved 2026-12-23) states that routing policies steer away from unhealthy targets through health checks, and that if all targets are unhealthy Cloud DNS behaves as if all were healthy. Enable health checking on the routing policy targets and do not expect traffic to leave a region whose targets are all unhealthy. Cloud DNS is covered by gcp-networking.
- Source: https://docs.cloud.google.com/architecture/infra-reliability-guide/design (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- The availability calculations cover only the infrastructure resources shown; the source says to also consider the internal design of the application and the DevOps processes and tools used to build, deploy and maintain the application, its dependencies and the infrastructure.
- The "Aggregate availability results" table in Options / Props summarizes the source's calculations; the source has no such table.
- Product-level setup belongs to gcp-load-balancing, gcp-compute, gcp-databases-relational (Cloud SQL, Spanner) and gcp-networking (Cloud DNS). See the deployment archetypes pages of the Architecture Center for the global archetype: https://docs.cloud.google.com/architecture/deployment-archetypes/global

## Related

- [infra-reliability-guide.md](./infra-reliability-guide.md)
- [infra-reliability-guide-building-blocks.md](./infra-reliability-guide-building-blocks.md)
- [infra-reliability-guide-traffic-load.md](./infra-reliability-guide-traffic-load.md)
- [infra-reliability-guide-manage-and-monitor.md](./infra-reliability-guide-manage-and-monitor.md)
