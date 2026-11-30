---
source: https://docs.cloud.google.com/architecture/deployment-archetypes/comparison
---

# Comparative analysis of the deployment archetypes

Compares the archetypes in terms of availability, robustness against outages, cost and operational complexity. The table covers the basic archetypes; for hybrid and multicloud, the archetype used for the Google Cloud part of the topology influences availability, robustness, cost and operational complexity.

## Signature / Usage

### Infrastructure availability

#### Zonal, regional, multi-regional, and global deployment archetypes

- Google Cloud infrastructure is built to support a target availability of 99.9% for zonal, 99.99% for regional, and 99.999% for multi-regional and global deployments. "These availability numbers are targets for the platform-level infrastructure."
- Application availability also depends on: design of the application; number of interdependent tiers in the stack; uptime SLAs of the Google Cloud services used; amount of redundant resources; location scopes of the resources.

#### Hybrid and multicloud deployment archetypes

- Overall availability depends on the infrastructure in each environment and the interdependencies between them.
- If critical interdependencies exist between components in Google Cloud and components outside it, overall availability is lower than that of the component with the least availability across all environments.
- If every component is deployed redundantly across Google Cloud and on-premises or other clouds, the redundancy helps ensure high availability.

### Robustness of infrastructure against zone and region outages

#### Zonal deployment archetype

- Not robust against zone outages. Plan recovery based on RPO and RTO, for example a passive or scaled-down replica in another (failover) zone: promote the database in the failover zone and update the load balancer to send traffic to the failover frontend.

#### Regional deployment archetype

- Robust against zone outages (a failure in one zone is unlikely to affect others); RTO is near zero if data is replicated synchronously. An outage affecting an entire region makes the application unavailable; plan recovery per RPO / RTO, for example a passive replica in a different region activated during region outages.

#### Multi-regional and global deployment archetypes

- Robust against zone and region outages; RTO is near zero if data is replicated synchronously. An application run as a globally distributed location-unaware stack gives the highest robustness against region outages.

#### Hybrid and multicloud deployment archetypes

- Depends on each environment's robustness and the interdependencies. If every component runs redundantly across Google Cloud and another environment, the application is robust against *any* Google Cloud outages. If critical interdependencies exist, robustness against Google Cloud outages depends on the archetype used for the Google Cloud part.

### Cost of Google Cloud resources

Cost depends on the services used, the number of resources provisioned, the period resources are retained or used, and the archetype. Estimate with the Google Cloud Pricing Calculator (https://cloud.google.com/products/calculator).

#### Zonal versus regional and multi-regional deployment archetypes

- Multi-regional might incur extra costs for redundant storage; consider cross-region data transfer costs for traffic crossing region boundaries.

#### Global deployment archetype

- Can use highly available global resources such as a global load balancer; setup and operating cost can be lower than a multi-regional deployment with multiple instances of regional resources. "However, global resources might entail higher costs in some cases." Example: the global load balancer requires Premium Tier networking, while regional load balancers can use Standard Tier.

#### Hybrid and multicloud deployment archetypes

- Consider additional costs such as hybrid or cross-cloud networking, and monitoring and managing resources across environments.

#### Considerations for all the deployment archetypes

- Also consider personnel expenses and overhead to design, build and maintain the deployment. To compare, consider the cost per *unit of work* (for example number of users served or requests processed). See the Well-Architected Framework cost optimization pillar.

### Operational complexity

#### Zonal versus regional and multi-regional deployment archetypes

- Zonal is easier to set up and operate. Running redundantly in multiple zones or regions requires more effort because:
  - The status of the stacks in multiple locations must be monitored, at the stack level and per component.
  - If a component becomes unavailable in any location, in-process requests must be handled gracefully.
  - Application changes must be rolled out carefully.
  - The databases must be synchronized across all the locations.

#### Global deployment archetype

- Can use global resources (global load balancer, global database), so effort can be lower than multi-regional with multiple regional instances, but you must carefully manage changes to global resources. Effort also depends on the variant:
  - A distributed, location-unaware application can be expanded and scaled with greater flexibility (for example, deploy components with critical end-user latency requirements only in the required locations and run the rest elsewhere).
  - Multiple regionally isolated stacks require higher effort for the same four reasons listed above.

#### Hybrid and multicloud deployment archetypes

- More effort than Google Cloud only: manage resources consistently across topologies; efficiently provision and manage resources across platforms (tools like Terraform help); security features and tools aren't standard across platforms, so administrators need skills across all platforms used.

## Options / Props

### Comparison of the basic archetypes

| Design consideration | Zonal | Regional | Multi-regional | Global |
|---|---|---|---|---|
| Infrastructure availability | 99.9% (3 nines) | 99.99% (4 nines) | 99.999% (5 nines) | 99.999% (5 nines) |
| Robustness of infrastructure against zone outages | RTO of hours or days | Near-zero RTO if replication is synchronous | Near-zero RTO if replication is synchronous | Near-zero RTO if replication is synchronous |
| Robustness of infrastructure against region outages | RTO of hours or days | RTO of hours or days | Near-zero RTO if replication is synchronous | Near-zero RTO if replication is synchronous |
| Cost of Google Cloud resources | Low | Medium | High | Medium |
| Operational complexity | Simpler than the other deployment archetypes | More complex than zonal | More complex than regional | Potentially simpler than multi-regional |

## Notes

- Source: https://docs.cloud.google.com/architecture/deployment-archetypes/comparison (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- For region-specific considerations the source points to Geography and regions (https://docs.cloud.google.com/docs/geography-and-regions#regions_and_zones). On availability factors it points to Building blocks of reliability in Google Cloud (https://docs.cloud.google.com/architecture/infra-reliability-guide/building-blocks).
- Pricing: this page links the Google Cloud Pricing Calculator; no prices are copied here.
- Network Service Tiers and load balancer setup belong to gcp-networking and gcp-load-balancing.

## Related

- [deployment-archetypes.md](./deployment-archetypes.md)
- [zonal.md](./zonal.md)
- [regional.md](./regional.md)
- [multiregional.md](./multiregional.md)
- [global.md](./global.md)
- [hybrid.md](./hybrid.md)
- [multicloud.md](./multicloud.md)
