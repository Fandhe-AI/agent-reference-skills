---
source: https://docs.cloud.google.com/architecture/regional-deployment-compute-engine
---

# Regional deployment on Compute Engine (architecture, use cases, system design)

Reference architecture for a multi-tier application on Compute Engine VMs in multiple zones within a region, aligned with the regional deployment archetype. It can be used to efficiently rehost (lift and shift) on-premises applications with minimal changes. Audience: cloud architects. This page covers the architecture, products, use cases and system-design guidance; security, reliability, cost, operations and performance are in the design-considerations page.

## Signature / Usage

### Architecture

- The application runs in active-active mode in isolated stacks deployed across three zones within a region, aligned with the regional deployment archetype.
- Based on the IaaS cloud model: you provision compute, networking and storage, retain full control of the infrastructure, and are responsible for the operating system, middleware and higher layers of the application stack.

### Use cases

- **Efficient migration of on-premises applications**: rehost (lift and shift) with minimal changes; all tiers are hosted on Compute Engine VMs.
- **Highly available application with users within a geographic area**: "We recommend a regional deployment architecture for applications that need robustness against zone outages but can tolerate some downtime caused by region outages." The application keeps running if at least one functioning component with adequate capacity exists in every tier.
- **Low latency for application users**: if all users are within a single geographic area such as a country, deploy in the region closest to them.
- **Low-latency networking between application components**: for example batch computing; inter-resource traffic stays within the region with no cross-region data transfer costs (intra-region network costs still apply).
- **Compliance with data residency requirements**: for example, "a country in Europe might require that all user data be stored and accessed in data centers that are located physically within Europe. To meet this requirement, you can run the application in a Google Cloud region in Europe."

### System design

#### Region selection

Consider these factors and requirements when choosing regions:

- Availability of Google Cloud services in each region.
- Availability of Compute Engine machine types in each region.
- End-user latency requirements.
- Cost of Google Cloud resources.
- Cross-regional data transfer costs.
- Regulatory requirements.
- Sustainability requirements.
- Some factors involve trade-offs; for example, the most cost-efficient region might not have the lowest carbon footprint.

#### Compute infrastructure

- Containers: run containerized applications in Google Kubernetes Engine (GKE) clusters.
- Serverless: to focus on data and applications instead of operating infrastructure, use serverless services like Cloud Run.
- VMs vs. containers vs. serverless is a trade-off between configuration flexibility and management effort. VMs and containers give more flexibility but you manage the resources; serverless deploys workloads to a preconfigured platform with minimal management effort.

#### Storage services

- The architecture uses regional Persistent Disk volumes for all tiers; they provide synchronous replication of data across two zones within a region.
- Google Cloud Hyperdisk provides better performance, flexibility and efficiency than Persistent Disk. With Hyperdisk Balanced you can provision IOPS and throughput separately and dynamically.
- Cloud Storage for low-cost storage replicated across locations:
  - Regional buckets: data replicated synchronously across the zones in the region.
  - Dual-region or multi-region buckets: data stored redundantly in at least two separate geographic locations; metadata written synchronously across regions, data replicated asynchronously. For dual-region buckets, turbo replication ensures objects are replicated across region pairs with an RPO of 15 minutes.
- Filestore regional instance: for data shared across multiple VMs in a region (for example all VMs in the web tier or application tier). Data is replicated synchronously across three zones in the region, which ensures high availability and robustness against zone outages. Can hold shared configuration files, common tools and utilities, and centralized logs, mounted on multiple VMs. For robustness against region outages, replicate the Filestore instance to a different region.
- Microsoft SQL Server: "we recommend using Cloud SQL for SQL Server." If Cloud SQL doesn't support your configuration requirements or you need operating system access, deploy a SQL Server failover cluster instance (FCI) and use the fully managed Google Cloud NetApp Volumes to provide continuous availability (CA) SMB storage.
- When designing storage, consider functional characteristics, resilience requirements, performance expectations and cost goals.

#### Database services

- The reference architecture uses a third-party database on Compute Engine VMs; installing and managing it involves effort and cost (updates, monitoring and ensuring availability, backups, recovery from failures).
- Alternative: a fully managed service such as Cloud SQL, AlloyDB for PostgreSQL, Bigtable, Spanner or Firestore; these provide uptime SLAs and default scalability and observability capabilities.
- If the workload needs an Oracle database, deploy it on a Compute Engine VM or use Oracle Database@Google Cloud.

#### Network design

- Choose a network design that meets business and technical requirements; a single VPC network or multiple VPC networks. See "Deciding whether to create multiple VPC networks" (https://docs.cloud.google.com/architecture/best-practices-vpc-design#decide-whether-to-create-multiple-vpcs) and "Decide the network design for your Google Cloud landing zone" (https://docs.cloud.google.com/architecture/landing-zones/decide-network-design).

## Options / Props

### Components of the architecture

| Component | Purpose |
|---|---|
| Regional external load balancer | Receives and distributes user requests to the web tier VMs. Use an appropriate load balancer type for the traffic type: Application Load Balancer for HTTP(S) traffic to web servers; Network Load Balancer for TCP traffic. |
| Regional managed instance group (MIG) for the web tier | Web tier on Compute Engine VMs in a regional MIG, the backend for the regional external load balancer; VMs in three zones, each hosting an independent instance of the web tier. |
| Regional internal load balancer | Distributes traffic from the web tier VMs to the application tier VMs; a regional internal Application Load Balancer or Network Load Balancer depending on requirements. |
| Regional MIG for the application tier | Application tier on VMs in a regional MIG, the backend for the internal load balancer; VMs in three zones, each hosting an independent instance of the application tier. |
| Third-party database deployed on a Compute Engine VM | For example PostgreSQL; you can deploy a standby database in another zone. Replication and failover capabilities depend on the database. Managed alternatives (Cloud SQL, AlloyDB for PostgreSQL) avoid the overhead and give built-in HA. |
| Virtual Private Cloud network and subnet | All resources use a single VPC network and subnet; multiple VPC networks or subnets are possible depending on requirements. |
| Cloud Storage dual-region bucket | Application and database backups; if a zone or region outage occurs, application and data aren't lost. Alternatively use Backup and DR Service to create, store and manage database backups. |

### Products used

| Product | Description (per the source) |
|---|---|
| Compute Engine | A secure and customizable compute service that lets you create and run VMs on Google's infrastructure. |
| Cloud Load Balancing | A portfolio of high performance, scalable, global and regional load balancers. |
| Cloud Storage | A low-cost, no-limit object store for diverse data types; replicated across locations for redundancy. |
| Virtual Private Cloud (VPC) | Global, scalable networking for workloads; includes VPC Network Peering, Private Service Connect, private services access and Shared VPC. |

## Notes

- Source: https://docs.cloud.google.com/architecture/regional-deployment-compute-engine (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Product setup (Compute Engine MIGs: gcp-compute; load balancers: gcp-load-balancing; storage and Backup and DR: gcp-storage; databases: gcp-databases-relational / gcp-databases-nosql; VPC: gcp-networking) belongs to the product skills.
- The source describes the reference architecture for Compute Engine VMs; it states the guidance isn't exhaustive.

## Related

- [regional-deployment-compute-engine-design-considerations.md](./regional-deployment-compute-engine-design-considerations.md)
- [regional.md](./regional.md)
- [deployment-archetypes.md](./deployment-archetypes.md)
