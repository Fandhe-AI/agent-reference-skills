---
source: https://docs.cloud.google.com/architecture/infra-reliability-guide/building-blocks
---

# Building blocks of reliability in Google Cloud

Regions and zones as failure domains, platform availability targets, how to calculate aggregate availability of an infrastructure stack (SLAs, redundancy, stack depth), location scopes of resources (zonal, regional, multi-region, global) and how to manage the risk of global resource outages.

## Signature / Usage

### Failure domains

- A failure domain is a resource or group of resources that can fail independently of other resources. A standalone Compute Engine VM is a failure domain; a Google Cloud region or zone is a failure domain consisting of a group of resources.
- When an application is distributed redundantly across failure domains it can achieve a higher aggregated availability than each failure domain provides.
- Regions are independent geographic areas that consist of zones; zones and regions are logical abstractions of underlying physical resources.

### Platform availability

Capabilities that help provide a reliable platform:

- Geographically separated regions (mitigate natural disasters and region outages on global services).
- Hardware redundancy and replication to avoid single points of failure.
- Live migration of resources during maintenance events (Compute Engine VMs can be moved to another host in the same zone).
- Secure-by-design infrastructure foundation and operational security controls.
- High-performance backbone network using software-defined networking (SDN) with edge-caching services.
- Continuous monitoring and reporting (Google Cloud Service Health Dashboard).
- Annual, company-wide Disaster Recovery Testing (DiRT) events.
- A change management approach emphasizing reliability across all phases of the software development lifecycle.
- The availability percentages are targets; the uptime SLAs of specific services might be different. Example: the uptime SLA for a Bigtable instance depends on the number of clusters, their distribution across locations, and the routing policy. Minimum uptime SLA with clusters in three or more regions is 99.999% with the multi-cluster routing policy; with the single-cluster routing policy the minimum is 99.9% regardless of the number and distribution of clusters. Multiple clusters: a multi-cluster instance in multiple zones within a single region with multi-cluster routing has a minimum uptime SLA of 99.99%; a single-cluster instance 99.9%.

### Aggregate infrastructure availability

- An infrastructure stack is the infrastructure resources (VMs, databases) that together run the application. The source's example stack: a regional external Application Load Balancer; a regional MIG backend with two Compute Engine VMs in different zones hosting web server instances; a regional internal passthrough Network Load Balancer between web and application servers; a second regional MIG with two VMs in different zones hosting application servers; a Cloud SQL Enterprise edition instance configured for HA (primary and standby in separate zones with synchronous replication and automatic failover).
- Aggregate availability depends on: Google Cloud SLAs, resource redundancy, stack depth.

#### Google Cloud SLAs

- The uptime SLAs of the services in the stack influence the minimum aggregate availability. The services chosen for each tier directly affect overall uptime. To increase the expected availability of a workload on a resource, provision redundant instances.

#### Resource redundancy

- Provision two or more identical instances and deploy the same workload on all (for example a MIG with multiple identical Compute Engine VMs for the web tier).
- Distributed across multiple failure domains (for example two zones), the availability you can expect is higher than each resource's uptime SLA, because the probability that every resource fails at once is lower than the probability of a coordinated failure in a single failure domain.
- Example: with a 99.9% SLA the failure probability is 0.1%; two instances in separate failure domains fail together with probability 0.0001% (0.1% x 0.1%), a theoretical availability of 99.9999%. The actual availability is limited to the target of the deployment location: 99.9% in a single zone, 99.99% for multi-zone, 99.999% across multiple regions.

#### Stack depth

- Depth is the number of distinct tiers. Tiers are typically tightly interdependent, so if any tier is unavailable the entire stack is unavailable.
- Aggregate availability of an N-tier stack: `tier1_availability * tier2_availability * tierN_availability`. Example: three tiers at 99.9% give approximately 99.7% (0.999 x 0.999 x 0.999). The aggregate availability of a multi-tier stack is lower than the availability of the tier providing the least availability. As the number of interdependent tiers increases, aggregate availability decreases.

#### Summary of design considerations

- The availability of each resource influences the stack; consider service SLAs when choosing services.
- Redundant instances improve availability but consider the effects on operational complexity, latency and cost.
- The number of tiers has an inverse relationship with aggregate availability.
- More example calculations (single-zone, multi-zone, multi-region with regional load balancing, multi-region with global load balancing) are in the design page of this guide.

### Location scopes

The location scope determines how far an infrastructure failure can affect a resource. Some scopes are fixed (VPC networks are global; Compute Engine VMs are zonal); for others you choose when provisioning (for example a zonal or regional GKE cluster).

#### Zonal resources

- Deployed within a single zone. Examples (not exhaustive): Compute Engine VMs, zonal MIGs, Google Cloud Hyperdisk volumes, single-zone GKE clusters, Filestore Basic and Zonal instances, Dataflow jobs, single-zone Cloud SQL instances, Managed Service for Apache Spark clusters on Compute Engine.
- A zone failure might affect zonal resources in that zone, but zones are designed to minimize correlated failures with other zones; a failure in a zone does not necessarily make all infrastructure in it unavailable (the zone defines the expected boundary). Protect by distributing or replicating across multiple zones or regions.

#### Regional resources

- Deployed redundantly across multiple zones in a region. Examples (not exhaustive): regional MIGs, regional Cloud Storage buckets, Hyperdisk Balanced High Availability volumes, regional GKE clusters with the default (multi-zone) configuration, VPC subnets, regional external Application Load Balancers, regional Spanner instances, Filestore Enterprise instances, Cloud Run services.
- Resilient to incidents in a specific zone; a region outage can affect some or all regional resources in that region (natural disasters, large-scale infrastructure failures).

#### Multi-region resources

- Distributed across specific regions. Examples: dual-region and multi-region Cloud Storage buckets, multi-region Spanner instances, multi-cluster (multi-region) Bigtable instances, multi-region key rings in Cloud Key Management Service. Resilient to incidents in specific regions and zones; an outage in multiple regions can affect some or all multi-region resources provisioned in them.

#### Global resources

- Available across all Google Cloud locations. Examples: projects, VPC networks including associated routes, Cloud DNS zones, global external Application Load Balancers, global key rings in Cloud KMS, Pub/Sub topics, Global secrets in Secret Manager.
- Resilient to zonal and regional incidents; these resources don't rely on infrastructure in any specific region. Google Cloud has systems and processes that help to minimize the risk of global infrastructure outages. Google also continually monitors the infrastructure, and quickly resolves any global outages.

### Recommendations to manage the risk of outages of global resources

- Careful management of changes to global resources: configuration is globally scoped, so setting up a single global resource is easier than operating multiple regional resources, but a critical configuration error can make it a single point of failure (for example an error in a global load balancer can make it unavailable across all geographies). Manage configuration changes carefully (see the manage-and-monitor page).
- Use of regional resources as defense-in-depth fallbacks: for exceptionally high availability requirements, deploy regional load balancers behind a global load balancer frontend; clients can prefer the global load balancer and fail over to the nearest regional load balancer if it is unavailable. To protect against global load balancer outages and configuration errors, implement an automated failover or bypass strategy with Cloud DNS and regional backup load balancers (see "Failover strategies for global external Application Load Balancers": https://docs.cloud.google.com/load-balancing/docs/https/global-applb-failover-overview).

### Example architecture with zonal, regional and global resources

- Source's example, inside a global VPC network: a global external Application Load Balancer sends requests to a regional MIG inside a regional subnet in `europe-west3`; the MIG runs two zonal Compute Engine VMs in separate zones (`europe-west3-a` and `europe-west3-b`), each attached to zonal Hyperdisk volumes. The application reads and writes a regional HA-configured Cloud SQL instance (primary and standby in separate zones, synchronous replication through regional Hyperdisk Balanced High Availability volumes, automatic backups in a multi-region Cloud Storage bucket in the EU).

## Options / Props

### Target availability by deployment location

| Deployment location | Availability (uptime) % | Estimated maximum downtime |
| --- | --- | --- |
| Single zone | 3 nines: 99.9% | 43.2 minutes in a 30-day month |
| Multiple zones in a region | 4 nines: 99.99% | 4.32 minutes in a 30-day month |
| Multiple regions | 5 nines: 99.999% | 26 seconds in a 30-day month |

### Compute services uptime SLAs

| Compute services | Monthly Uptime SLA | Estimated maximum downtime in a 30-day month |
| --- | --- | --- |
| Compute Engine VM | 99.9% | 43.2 minutes |
| Google Kubernetes Engine (GKE) Autopilot pods in multiple zones | 99.9% | 43.2 minutes |
| Cloud Run service | 99.95% | 21.6 minutes |

### Database services uptime SLAs

| Database services | Monthly Uptime SLA | Estimated maximum downtime in a 30-day month |
| --- | --- | --- |
| Cloud SQL for PostgreSQL instance (Enterprise edition, HA configuration) | 99.95% | 21.6 minutes |
| AlloyDB for PostgreSQL instance (HA configuration) | 99.99% | 4.32 minutes |
| Spanner multi-region instance | 99.999% | 26 seconds |

### Aggregate availability by stack depth (every tier 99.9%)

| Tier | Stack A | Stack B | Stack C |
| --- | --- | --- | --- |
| Frontend | 99.9% | 99.9% | 99.9% |
| Application tier | 99.9% | 99.9% | 99.9% |
| Middle tier | -- | 99.9% | 99.9% |
| Data tier | -- | -- | 99.9% |
| Aggregate availability of the stack | 99.8% | 99.7% | 99.6% |
| Estimated maximum downtime of the stack in a 30-day month | 86 minutes | 130 minutes | 173 minutes |

### Resilience by resource scope

| Resource scope | Resilience | Recommendations to mitigate the effects of infrastructure outages |
| --- | --- | --- |
| Zonal | Low | Deploy the resources redundantly in multiple zones or regions. |
| Regional | Medium | Deploy the resources redundantly in multiple regions. |
| Multi-region or global | High | Manage changes carefully, and use defense-in-depth fallbacks where possible. For more information, see Recommendations to manage the risk of outages of global resources. |

### Example architecture resilience

| Resource | Resilience to outages |
| --- | --- |
| VPC network | VPC networks, including associated routes, are global resources that are resilient to zone and region outages. |
| Subnets | VPC subnets are regional resources. They are resilient to zone outages. |
| Global external Application Load Balancer | Global external Application Load Balancers are resilient to zone and region outages. |
| Regional MIG | Regional MIGs are resilient to zone outages. |
| Compute Engine VMs | Compute Engine VMs are zonal resources. If a zone outage occurs, the individual Compute Engine VMs might be affected. However, the application can continue to serve requests because the backend for the load balancer is a regional MIG, and not standalone VMs. |
| Cloud SQL instances | The Cloud SQL deployment in this architecture is configured for HA; that is, the deployment includes a primary-standby pair of database instances. The primary database is replicated synchronously to the standby database by using Hyperdisk Balanced High Availability volumes. - If an outage occurs in the zone that hosts the primary database, the Cloud SQL service fails over to the standby database automatically. - If a region outage occurs, you can restore the database in a different region by using the database backups. |
| Multi-region Cloud Storage bucket | Data that's stored in multi-region Cloud Storage buckets is resilient to single-region outages. |
| Hyperdisk volumes | Most Hyperdisk volume types are zonal resources. For HA, you can use Hyperdisk Balanced High Availability volumes. Data is replicated synchronously across two zones in the same region. To prepare for recovery from region outages, you can schedule snapshots of Hyperdisk volumes and store the snapshots in a multi-region Cloud Storage bucket. |

## Notes

- Source inconsistency: the source says global resources such as Pub/Sub topics "don't rely on infrastructure in any specific region"; the Pub/Sub documentation (https://docs.cloud.google.com/pubsub/docs/resource-location-restriction, retrieved 2026-12-23) states that messages published to the global endpoint are stored in the nearest region unless a message storage policy restricts the regions, so message data does reside in specific regions. Do not assume a global resource carries no regional data placement; set a message storage policy where data location matters. Pub/Sub is covered by gcp-messaging-workflows.
- Source inconsistency: the source says "you can restore the database in a different region by using the database backups"; the Cloud SQL documentation (https://docs.cloud.google.com/sql/docs/postgres/intro-to-cloud-sql-disaster-recovery, retrieved 2026-12-23) states that Cloud SQL is a regional service, that disaster recovery normally uses a cross-region read replica which you promote, that failover through export/import or backup/restore is slower, and that replication is asynchronous so the RPO of a cross-region failover is likely non-zero. Do not assume a regional outage costs no data or that a backup restore meets a tight RTO; define RPO and RTO and choose a replica-based design when needed. Cloud SQL is covered by gcp-databases-relational.
- Source inconsistency: the source says Compute Engine VMs "can be moved to another host in the same zone" by using live migration; the Compute Engine documentation (https://docs.cloud.google.com/compute/docs/instances/live-migration-process, retrieved 2026-12-23) states that live migration is not supported for VMs with GPUs attached, Cloud TPUs, bare metal instances and some other types, which must stop or terminate (and optionally restart) on a host maintenance event. Do not assume every VM is live migrated; set the maintenance behavior and restart handling for those types. Compute Engine host maintenance is covered by gcp-compute.
- Source: https://docs.cloud.google.com/architecture/infra-reliability-guide/building-blocks (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- The source: "The availability percentages in the preceding table are targets. The uptime SLAs for specific Google Cloud services might differ from these availability targets." For the SLA of a specific service see Google Cloud Service Level Agreements: https://cloud.google.com/terms/sla
- The source links the landing zone page "Decide a resource hierarchy for your Google Cloud landing zone": https://docs.cloud.google.com/architecture/landing-zones/decide-resource-hierarchy
- Product-level behavior belongs to gcp-compute, gcp-gke, gcp-storage, gcp-databases-relational, gcp-databases-nosql, gcp-load-balancing and gcp-networking.

## Related

- [infra-reliability-guide.md](./infra-reliability-guide.md)
- [infra-reliability-guide-design.md](./infra-reliability-guide-design.md)
- [infra-reliability-guide-manage-and-monitor.md](./infra-reliability-guide-manage-and-monitor.md)
