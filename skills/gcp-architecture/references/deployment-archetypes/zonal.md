---
source: https://docs.cloud.google.com/architecture/deployment-archetypes/zonal
---

# Zonal deployment archetype

In the basic zonal archetype the application runs in a single Google Cloud zone. To recover from zone outages, a dual-zone architecture provisions a passive replica of the application stack in a second (failover) zone.

## Signature / Usage

### Topology

- Basic: the application runs in a single zone.
- Dual-zone: a passive replica of the application stack is provisioned in a second (failover) zone.
- If an outage occurs in the primary zone: promote the standby database to be the primary (write) database and update the load balancer to send traffic to the frontend in the failover zone.

### Use cases

- **Cloud development and test environments**: build a low-cost environment for development and testing.
- **Applications that don't need high availability**: might be sufficient for applications that can tolerate downtime.
- **Low-latency networking between application components**: a single-zone architecture might be well suited for applications such as batch computing that need low-latency and high-bandwidth network connections among the compute nodes.
- **Migration of commodity workloads**: a cloud migration path for commodity on-premises applications for which you have no control over the code or that can't support architectures beyond a basic active-passive topology.
- **License-restricted software**: might be well suited for license-restricted systems where running more than one instance at a time is either too expensive or isn't permitted.

### Design considerations

#### Zone outages

- If the application runs in a single zone with no failover zone, when a zone outage occurs the application can't serve requests.
- To prevent this, "you must maintain a passive replica of the infrastructure stack in another (failover) zone in the same region."
- On an outage in the primary zone: promote the database in the failover zone to primary and ensure incoming traffic is routed to the frontend in the failover zone.
- After Google resolves the outage, you can either *fail back* to the primary zone or make it the new failover zone.

#### Region outages

- If a region outage occurs, you must wait for Google to resolve the outage and then verify that the application works as expected.
- If you need robustness against region outages, consider the multi-regional archetype.

### Reference architecture

- Single-zone deployment on Compute Engine: https://docs.cloud.google.com/architecture/single-zone-deployment-compute-engine.

## Notes

- Source: https://docs.cloud.google.com/architecture/deployment-archetypes/zonal (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- For region-specific considerations the source points to Geography and regions: https://docs.cloud.google.com/docs/geography-and-regions#regions_and_zones

## Related

- [deployment-archetypes.md](./deployment-archetypes.md)
- [regional.md](./regional.md)
- [comparison.md](./comparison.md)
