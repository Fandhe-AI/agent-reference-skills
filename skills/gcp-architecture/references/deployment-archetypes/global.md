---
source: https://docs.cloud.google.com/architecture/deployment-archetypes/global
---

# Global deployment archetype

In the global archetype the application runs in multiple Google Cloud regions across the globe, either as a distributed location-unaware stack or as multiple regionally isolated stacks. In both cases a global anycast load balancer distributes traffic to the appropriate region.

## Signature / Usage

### Topology

- The application writes data to and reads from a synchronously replicated database that's available in all the regions, like Spanner with multi-region configuration. Other components (cache, object store) can also be global.
- **Distributed location-unaware variant**: frontend and backend instances (typically microservices) are distributed across multiple zones in three regions. A global anycast load balancer distributes incoming traffic to an appropriate frontend instance based on the availability and capacity of the instances and their geographical proximity to the traffic source. Cross-region internal load balancers distribute traffic from frontends to backends based on availability and capacity. The database is synchronously replicated and available across regions.
- **Regionally isolated variant**: stacks run in multiple zones in two regions. Similar to the multi-regional archetype but with a global anycast load balancer instead of DNS routing. The load balancer sends traffic to a frontend in the region nearest to the user; both stacks read and write one synchronously replicated database available across both regions. If either region has an outage, the global load balancer sends requests to a frontend in the other region.

### Use cases

#### Highly available application for a global audience

- "We recommend the global deployment archetype for applications that serve users across the world and, therefore, need high availability and robustness against outages in multiple regions."

#### Opportunity to optimize cost and simplify operations

- Using highly available global resources (global load balancer, global database), compared to a multi-regional deployment, can lower costs and simplify operations because you provision and manage fewer resources.

### Design considerations

#### Storage, replication, and networking costs

- Cross-location network traffic can be high compared to a regional deployment, and you might store and replicate more data. For business-critical applications, the availability advantage might outweigh the higher networking and storage costs.

#### Managing changes to global resources

- To help ensure global resources don't become single points of failure (SPOF), "you must carefully manage configuration changes to global resources" (see the infrastructure reliability guide, building blocks).

### Reference architecture

- Global deployment with Compute Engine and Spanner: https://docs.cloud.google.com/architecture/global-deployment-compute-engine-spanner.

## Notes

- Source: https://docs.cloud.google.com/architecture/deployment-archetypes/global (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Spanner multi-region configurations: https://docs.cloud.google.com/spanner/docs/instance-configurations#multi-region-configurations (product setup belongs to gcp-databases-relational).

## Related

- [deployment-archetypes.md](./deployment-archetypes.md)
- [multiregional.md](./multiregional.md)
- [comparison.md](./comparison.md)
