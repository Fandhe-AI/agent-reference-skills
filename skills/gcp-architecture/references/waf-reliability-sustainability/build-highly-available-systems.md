---
source: https://docs.cloud.google.com/architecture/framework/reliability/build-highly-available-systems
---

# Build highly available systems through resource redundancy

This principle in the reliability pillar provides recommendations to plan, build, and manage resource redundancy, which can help you to avoid failures. It is relevant to the scoping focus area of reliability.

## Signature / Usage

### Principle overview

- After you decide the level of reliability you need, you must design your systems to avoid any single points of failure.
- Every critical component must be replicated across multiple machines, zones, and regions. For example, a critical database can't be located in only one region, and a metadata server can't be deployed in only one zone or region; if the sole zone or region has an outage, the system has a global outage.

### Identify failure domains and replicate services

- Map out the system's failure domains, from individual VMs to regions, and design for redundancy across them.
- Distribute and replicate services and applications across multiple zones and regions for high availability.
- Configure automatic failover so services and applications stay available during zone or region outages.

### Detect and address issues promptly

- Continuously track the status of failure domains.
- You can monitor current status of Google Cloud services in all regions by using the Google Cloud Service Health dashboard, and view incidents relevant to your project by using Personalized Service Health.
- You can use load balancers to detect resource health and automatically route traffic to healthy backends.

### Test failover scenarios

- "Like a fire drill, regularly simulate failures" to validate the effectiveness of replication and failover strategies.
- The source points to simulating a zone outage for a regional MIG and simulating a zone failure in GKE regional clusters.

## Notes

- Related product docs named by the source: Service Health dashboard https://status.cloud.google.com/ ; Personalized Service Health https://docs.cloud.google.com/service-health/docs/overview ; Health checks overview https://docs.cloud.google.com/load-balancing/docs/health-check-concepts ; Simulate a zone outage for a regional MIG https://docs.cloud.google.com/compute/docs/instance-groups/regional-mig-simulate-zonal-outage ; Simulate a zone failure in GKE regional clusters https://docs.cloud.google.com/kubernetes-engine/docs/tutorials/simulate-zone-failure ; multi-zone and multi-region examples https://docs.cloud.google.com/architecture/infra-reliability-guide/design#deployment_architectures
- Product how-to belongs to `gcp-load-balancing`, `gcp-compute`, `gcp-gke`, and `gcp-observability`.
- Source: https://docs.cloud.google.com/architecture/framework/reliability/build-highly-available-systems (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [reliability.md](./reliability.md)
- [set-targets.md](./set-targets.md)
- [horizontal-scalability.md](./horizontal-scalability.md)
- [perform-testing-for-recovery-from-failures.md](./perform-testing-for-recovery-from-failures.md)
