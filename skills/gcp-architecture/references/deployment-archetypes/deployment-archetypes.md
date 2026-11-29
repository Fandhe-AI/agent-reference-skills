---
source: https://docs.cloud.google.com/architecture/deployment-archetypes
---

# Deployment archetypes overview

A deployment archetype is an abstract, provider-independent model used as the foundation for application-specific deployment architectures. The guide describes six archetypes (zonal, regional, multi-regional, global, hybrid, multicloud), with use cases and design considerations for each, plus a comparative analysis on availability, cost, performance and operational efficiency.

## Signature / Usage

### What is a deployment archetype?

- "A deployment archetype is an abstract, provider-independent model that you use as the foundation to build application-specific *deployment architectures* that meet your business and technical requirements."
- Each archetype specifies a combination of failure domains where an application can run. Failure domains can be one or more Google Cloud zones or regions, and can extend to on-premises data centers or failure domains in other cloud providers.
- Zonal, regional, multi-regional and global are the *basic* archetypes. Hybrid and multicloud are *composite* archetypes: the cloud topology is based on one of the basic archetypes.
- Deployment archetypes are different from location scopes. The location scope of a resource defines its availability boundary (for example, a Compute Engine VM is *zonal*: a zone outage affects the VM). Distributing VMs across multiple zones gives a highly available architecture based on the *regional* archetype.

### Why choose an archetype first

- Choosing an archetype simplifies later decisions on products and features. Example from the source: for a highly available containerized application, if you choose the regional archetype, regional GKE clusters are more appropriate than zonal GKE clusters.
- Choosing involves tradeoffs between availability, cost and operational complexity. Example: an application serving users in multiple countries that needs high availability might use multi-regional; an internal application used by employees in a single geographical region might prioritize cost over availability and use regional.

### Zonal

- The application runs within a single Google Cloud zone.
- Use cases: development and test environments; applications that don't need high availability; low-latency networking between application components; migrating commodity workloads; applications that use license-restricted software.
- Design considerations: downtime during zone outages. For business continuity, provision a passive replica of the application in another zone in the same region and restore from it if a zone outage occurs.

### Regional

- The application runs independently in two or more zones within a single Google Cloud region.
- Use cases: highly available applications that serve users within a geographic area; compliance with data residency and sovereignty requirements.
- Design considerations: downtime during region outages (for business continuity, back up the application and data to another region and restore from the backups); cost and effort to provision and manage redundant resources.

### Multi-regional

- The application runs independently in multiple zones across two or more regions. DNS routing policies route incoming traffic to the regional load balancers, which distribute traffic to the zonal replicas.
- Use cases: highly available application with geographically dispersed users; applications that require low end-user latency; compliance with data residency and sovereignty requirements by using a geofenced DNS routing policy.
- Design considerations: cost for cross-region data transfer and data replication; operational complexity.

### Global

- The application runs across Google Cloud regions worldwide, either as a globally distributed (location-unaware) stack or as regionally isolated stacks. A global anycast load balancer distributes traffic to the region nearest to the user. Other components (database, cache, object store) can also be global.
- Variant 1 (globally distributed): a global anycast load balancer forwards requests to an application stack distributed across multiple regions that uses a globally replicated database.
- Variant 2 (regionally isolated stacks): the load balancer forwards requests to a stack in one of the regions; all stacks use a single, globally replicated database.
- Use cases: highly available applications that serve globally dispersed users; opportunity to optimize cost and simplify operations by using global resources instead of multiple instances of regional resources.
- Design considerations: costs for cross-region data transfer and data replication.

### Hybrid

- Certain parts of the application are deployed in Google Cloud and other parts run on-premises. The Google Cloud topology can use the zonal, regional, multi-regional or global archetype.
- Use cases: DR site for on-premises workloads; on-premises development for cloud applications; progressive migration to the cloud for legacy applications; enhancing on-premises applications with cloud capabilities.
- Design considerations: setup effort and operational complexity; cost of redundant resources.

### Multicloud

- Some parts of the application are deployed in Google Cloud and other parts in other cloud platforms. The topology in each cloud platform can use the zonal, regional, multi-regional or global archetype.
- Use cases: Google Cloud as the primary site and another cloud as a DR site; enhancing applications with advanced Google Cloud capabilities.
- Design considerations: setup effort and operational complexity; cost of redundant resources and cross-cloud network traffic.

## Options / Props

### Overview of the deployment archetypes

| Archetype | Kind | Where the application runs | Use cases (summary) | Design considerations (summary) |
|---|---|---|---|---|
| Zonal | Basic | Single zone | Dev/test; no-HA apps; low-latency components; commodity workloads; license-restricted software | Downtime during zone outages |
| Regional | Basic | 2+ zones in one region | HA for users in one geographic area; data residency and sovereignty | Downtime during region outages; cost and effort of redundant resources |
| Multi-regional | Basic | Multiple zones across 2+ regions | HA for dispersed users; low end-user latency; data residency with geofenced DNS policy | Cross-region transfer and replication cost; operational complexity |
| Global | Basic | Regions worldwide | HA for globally dispersed users; cost and operations optimization with global resources | Cross-region transfer and replication cost |
| Hybrid | Composite | Google Cloud + on-premises | DR site; on-prem development; progressive migration; cloud capabilities | Setup effort and operational complexity; redundant resource cost |
| Multicloud | Composite | Google Cloud + other clouds | Other cloud as DR site; Google Cloud capabilities | Setup effort and operational complexity; redundant resource and cross-cloud traffic cost |

## Notes

- Source: https://docs.cloud.google.com/architecture/deployment-archetypes (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The table in Options / Props summarizes the source's prose; the source has no such table.
- The guide cites Anna Berenberg and Brad Calder, "Deployment Archetypes for Cloud Applications", ACM Computing Surveys, Volume 55, Issue 3, Article No. 61, pp 1-48.

## Related

- [zonal.md](./zonal.md)
- [regional.md](./regional.md)
- [multiregional.md](./multiregional.md)
- [global.md](./global.md)
- [hybrid.md](./hybrid.md)
- [multicloud.md](./multicloud.md)
- [comparison.md](./comparison.md)
