---
source: https://docs.cloud.google.com/architecture/deployment-archetypes/multiregional
---

# Multi-regional deployment archetype

In the multi-regional archetype the application runs in two or more Google Cloud regions, with application data replicated across all the regions. To help ensure fast and synchronous replication, the regions are typically within a continent.

## Signature / Usage

### Topology

- Example: two isolated multi-tier application stacks run independently in two regions; in each region the application runs in three zones. The databases in the two regions are replicated.
- Replication mode: "If the workload has a low recovery point objective (RPO) or if it requires strong cross-region consistency of data, then the database replication needs to be synchronous. Otherwise, the databases can be replicated asynchronously."
- User requests are routed to regional load balancers by using DNS routing policies. If an outage occurs in either region, DNS routes user requests to the load balancer in the other region.

### Use cases

#### High availability for geographically dispersed users

- "We recommend a multi-regional deployment for applications that are business-critical and where high availability and robustness against region outages are essential."
- If a region becomes unavailable (even a large-scale disruption caused by a natural disaster), users don't experience downtime; traffic is routed to the other regions. If data is replicated synchronously, the recovery time objective (RTO) is near zero.

#### Low latency for application users

- If users are within a specific geographical area such as a continent, multi-regional gives a balance between availability and performance. The source says: "When one of the regions has an outage, the global load balancer sends requests that originate in that region to another region." Users don't perceive significant performance impact because the regions are within a geographical area (see the Source inconsistency line in Notes).

#### Compliance with data residency and sovereignty requirements

- Can help meet data residency and operational sovereignty requirements. Example: "a country in Europe might require that all user data be stored and accessed in data centers that are located physically within the country. You can deploy the application to Google Cloud regions in Europe and use DNS with a geofenced routing policy to route traffic to the appropriate region." (see Notes).

### Design considerations

- Provisioning and managing redundant resources across locations can create high cross-location network traffic, and data is stored and replicated across regions.
- Consider the potentially higher cost of cloud resources and network traffic, and the complexity of operating the deployment. For business-critical applications, the availability advantage might outweigh the increased cost and operational complexity.

### Reference architecture

- Multi-regional deployment on Compute Engine: https://docs.cloud.google.com/architecture/multiregional-vms.

## Notes

- Data residency example: the requirement in the source's example is data centers "located physically within the country", and the source links the list of Google Cloud locations in Europe (https://cloud.google.com/about/locations#europe). A region elsewhere in Europe does not meet a requirement to keep data within one country; to meet the example requirement, the regions that hold that country's user data must be located in that country, with the geofenced routing policy sending its users there (editorial clarification of the source's example).
- Source inconsistency: the architecture section says "user requests are routed to regional load balancers by using DNS routing policies" and that during an outage "DNS routes user requests to the load balancer in the other region", while the low-latency use case says "the global load balancer sends requests that originate in that region to another region". The two statements describe different failover mechanisms; the architecture this page describes (and the distinction from the global archetype in global.md) uses DNS routing policies in front of regional load balancers.
- Source: https://docs.cloud.google.com/architecture/deployment-archetypes/multiregional (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Geofenced DNS routing policy: https://docs.cloud.google.com/dns/docs/policies-overview#geo-fenced-policy (setup belongs to gcp-networking).

## Related

- [deployment-archetypes.md](./deployment-archetypes.md)
- [regional.md](./regional.md)
- [global.md](./global.md)
- [comparison.md](./comparison.md)
