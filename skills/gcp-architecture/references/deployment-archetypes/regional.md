---
source: https://docs.cloud.google.com/architecture/deployment-archetypes/regional
---

# Regional deployment archetype

In the regional archetype, instances of the application run in two or more zones within a single Google Cloud region. All instances use a centrally managed, shared repository of configuration files, and application data is replicated synchronously across all the zones.

## Signature / Usage

### Topology

- Example topology: frontend and backend components run independently in three zones of one region. An external load balancer forwards user requests to one of the frontends; an internal load balancer forwards traffic from the frontends to the backends. The database is replicated across zones; if a zone outage occurs, the database fails over to a replica in another zone.
- This topology is robust against zone outages, but not against region outages.
- To recover from region outages, deploy a passive replica of the application in a second (failover) region. When an outage occurs in the primary region: promote the database in the failover region and use DNS routing policies to route traffic to the load balancer in the failover region.
- To optimize the cost of the failover infrastructure, you can operate the failover region at a lower capacity by deploying fewer resources.

### Use cases

#### Highly available application with users within a geographic area

- "We recommend the regional deployment archetype for applications that need robustness against zone outages but can tolerate some downtime caused by region outages."
- If any part of the stack fails, the application continues to run if at least one functioning component with adequate capacity exists in every tier. On a zone outage the stack continues in the other zones.

#### Low latency for application users

- If users are within a geographic area such as a single country, deploying in the region closest to users optimizes network latency for user requests.

#### Low-latency networking between application components

- Might be well suited for applications such as batch computing needing low-latency, high-bandwidth connections among compute nodes. All resources are in one region, so inter-resource traffic stays within the region, with low latency and no cross-region data transfer costs. Intra-region network costs still apply.

#### Compliance with data residency and sovereignty requirements

- Can help meet regulatory requirements for data residency and operational sovereignty. Example: "a country in Europe might require that all user data be stored and accessed in data centers that are located physically within the country. To help meet this requirement, you can deploy the application to a Google Cloud region in Europe." (see Notes).

### Design considerations

#### Downtime during region outages

- When a region outage occurs, the application is down. Reduce the downtime by maintaining a passive (failover) replica of the infrastructure stack in another region; on an outage, activate the stack in the failover region and use DNS routing policies to route traffic to its load balancer.

#### Cost of redundant resources

- A multi-zone architecture typically has more cloud resources than a single-zone deployment. For applications needing robustness against zone outages, the availability advantage might justify the higher cost.

### Reference architecture

- Regional deployment on Compute Engine VMs: see [regional-deployment-compute-engine.md](./regional-deployment-compute-engine.md).

## Notes

- Data residency example: the requirement in the source's example is data centers "located physically within the country", and the source links the list of Google Cloud locations in Europe (https://cloud.google.com/about/locations#europe). A region elsewhere in Europe does not meet a requirement to keep data within one country; to meet the example requirement, the region must be located in that country (editorial clarification of the source's example).
- Source: https://docs.cloud.google.com/architecture/deployment-archetypes/regional (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- DNS routing policies: https://docs.cloud.google.com/dns/docs/policies-overview#routing_policies (product setup belongs to gcp-networking).

## Related

- [deployment-archetypes.md](./deployment-archetypes.md)
- [zonal.md](./zonal.md)
- [multiregional.md](./multiregional.md)
- [regional-deployment-compute-engine.md](./regional-deployment-compute-engine.md)
- [comparison.md](./comparison.md)
