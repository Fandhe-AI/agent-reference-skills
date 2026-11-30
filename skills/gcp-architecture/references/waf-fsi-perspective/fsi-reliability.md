---
source: https://docs.cloud.google.com/architecture/framework/perspectives/fsi/reliability
---

# FS perspective: Reliability

Principles and recommendations to design, deploy, and operate reliable financial services (FS) workloads in Google Cloud, aligned with the reliability pillar of the Well-Architected Framework. "For financial institutions, reliable and resilient infrastructure is both a business need and a regulatory imperative." Operational resilience is an outcome of reliability: "the ability to absorb, adapt to, and recover from disruptions", which helps meet strict regulatory requirements and avoid intolerable harm to customers. The key building blocks of reliability are regions, zones, and the location scopes of resources: zonal, regional, multi-regional, global.

## Signature / Usage

### Regulatory requirements

- FS organizations operate under strict reliability mandates by regulators such as the Federal Reserve System (US), the European Banking Authority (EU), and the Prudential Regulation Authority (UK). Regulators emphasize operational resilience: the ability to withstand disruptions, recover effectively, and maintain critical services, which requires a harmonized approach for managing technological risks and dependencies on third parties.
- Common themes across most jurisdictions:
  - **Cybersecurity and technological resilience**: strengthen defenses against cyber threats and ensure resilience of IT systems.
  - **Third-party risk management**: manage risks of outsourcing services to providers of information and communication technology (ICT).
  - **Business continuity and incident response**: robust planning to maintain critical operations during disruptions and recover effectively.
  - **Protecting financial stability**: soundness and stability of the broader financial system.

Core principles: prioritize multi-zone and multi-region deployments; eliminate single points of failure (SPOFs); understand and manage aggregate availability; implement a robust DR strategy; leverage managed services; automate infrastructure provisioning and recovery processes.

### Prioritize multi-zone and multi-region deployments

"For critical financial services applications, we recommend that you use a multi-region topology that's distributed across at least two regions and across three zones within each region." Regulations often prescribe this because if a failure occurs in one zone or region, most jurisdictions consider a severe disruption to a second zone to be a plausible consequence (the other location might receive exceptionally high additional traffic).

- Prefer resources with a wider locational scope: regional instead of zonal, multi-regional or global instead of regional. This helps avoid the need to restore operations from backups.
- In each region, use three zones rather than two. To handle failovers, "overprovision capacity by a third more than the estimate".
- Minimize manual recovery steps with active-active deployments:
  - Distributed databases like Spanner provide built-in redundancy and synchronization across regions.
  - The HA feature of Cloud SQL provides a topology that's near active-active, with read replicas across zones, with a recovery point objective (RPO) between regions that's close to 0.
- Distribute user traffic across regions with Cloud DNS and a regional load balancer in each region. A global load balancer is another option depending on requirements and criticality (see "Benefits and risks of global load balancing for multi-region deployments" in the infrastructure reliability guide).
- Store data in multi-region services like Spanner and Cloud Storage.

### Eliminate single points of failure

Distribute resources across locations and use redundant resources so no SPOF affects the whole application stack.

- Avoid deploying just a single application server or database.
- Ensure automatic recreation of failed VMs with managed instance groups (MIGs).
- Distribute traffic evenly with load balancing.
- Use HA configurations for databases such as Cloud SQL.
- Improve data availability with regional persistent disks with synchronous replication.

### Understand and manage aggregate availability

The aggregate availability of a system is affected by the availability of each tier or component; the number of tiers has an inverse relationship with aggregate availability.

- Calculate aggregate availability of a multi-tier stack as `tier1_availability × tier2_availability × tierN_availability`. Source example (a diagram of four services): each tier provides 99.9%, but aggregate availability is lower at 99.6% (0.999 × 0.999 × 0.999 × 0.999). In general, the aggregate availability of a multi-tier stack is lower than the availability of the tier that provides the least availability.
- Where feasible, choose *parallelization* over *chaining*; with parallelized services the end-to-end availability is higher than that of each individual service. Source example (a diagram of two services A and B, each with an SLA of 99%): chained services yield only 98% (.99 × .99); parallelized services yield 99.99%, because each runs independently. The formula for parallelized services is `1 − (1 − A) × (1 − B)`.
- Choose Google Cloud services with uptime SLAs that help meet the required overall uptime for the stack.
- Consider trade-offs between availability, operational complexity, latency, and cost. "Increasing the number of nines of availability generally costs more, but doing so helps you meet regulatory requirements."
- Example from the source: 99.9% availability (three nines) means a potential downtime of 86 seconds in a 24-hour day; 99% (two nines) means 864 seconds over the same period, "10 times more downtime than with three nines".
- For critical financial services the architecture options might be limited, but "it's critical to identify the availability requirements and accurately calculate availability" to assess the implications of design decisions on architecture and budget.

### Implement a robust DR strategy

Create well-defined plans for different disaster scenarios, including zonal and regional outages, to recover from a disruption and resume normal operations with minimal impact.

- DR and high availability (HA) are different concepts. In cloud deployments, in general, DR applies to multi-region deployments and HA applies to regional deployments; these deployment archetypes support different replication mechanisms.
- **HA**: many managed services provide synchronous replication between zones within a single region by default; they support a zero or near-zero recovery time objective (RTO) and RPO, enabling an active-active topology without any SPOF.
- **DR**: for workloads deployed across two or more regions, if you don't use multi-regional or global services, you must define a replication strategy, typically asynchronous. Carefully assess how it affects RTO and RPO for critical applications, and identify manual or semi-automated operations needed for failover.
- For financial institutions the choice of failover region might be limited by regulations about data sovereignty and data residency. If you need an active-active topology across two regions, "we recommend that you choose managed multi-regional services, like Spanner and Cloud Storage, especially when data replication is critical".

Recommendations:

- Use managed multi-regional storage services for data.
- Take snapshots of persistent disk data and store the snapshots in multi-region locations.
- When you use regional or zonal resources, set up data replication to other regions.
- Validate that DR plans are effective by testing the plan regularly.
- Be aware of RTO and RPO and their correlation to the impact tolerance stipulated by financial regulations in your jurisdiction.

### Leverage managed services

Use managed services for built-in backups, HA, and scalability.

- Managed services in Google Cloud provide HA backed by SLAs and built-in backup mechanisms and resilience features.
- Data management: Cloud SQL, Cloud Storage, Spanner.
- Compute and application hosting: Compute Engine MIGs and Google Kubernetes Engine (GKE) clusters; regional MIGs and GKE regional clusters are resilient to zone outages.
- Use managed multi-regional services for resilience against region outages.
- Identify the need for *exit plans* for services with unique characteristics. "Financial regulators like the FCA, PRA, and EBA require firms to have strategies and contingency plans for data retrieval and operational continuity if the relationship with a cloud provider ends. Firms must assess the exit feasibility before entering into cloud contracts and they must maintain the ability to change providers without operational disruption."
- Verify that services support exporting data to an open format like CSV, Parquet, and Avro, and check whether they are based on open technologies, like GKE support for the Open Container Initiative (OCI) format or Managed Service for Apache Airflow.

### Automate the infrastructure provisioning and recovery processes

Automation minimizes human errors and reduces time and resources needed to respond to incidents, for faster recovery and more consistent results.

- Use infrastructure as code (IaC) tools like Terraform.
- Reduce manual intervention by automating failover. Example: Eventarc or Workflows can automatically trigger remedial actions in response to issues observed through audit logs.
- Increase capacity during failover with autoscaling.
- Automatically apply policies and guardrails for regulatory requirements across the cloud topology during service deployment by adopting platform engineering.

## Options / Props

| Concept | HA | DR |
|---------|----|----|
| Applies to (in general, for cloud deployments) | Regional deployments | Multi-region deployments |
| Replication | Many managed services provide synchronous replication between zones in a region by default | Asynchronous, typically, unless using multi-regional or global services |
| RTO / RPO | Many managed services support a zero or near-zero RTO and RPO | Assess the effect of replication on RTO and RPO; identify manual or semi-automated failover operations |

| Chained vs parallelized (source example, two services with an SLA of 99% each) | Aggregate availability |
|---|---|
| Chained | 98% (.99 × .99) |
| Parallelized | 99.99% (`1 − (1 − A) × (1 − B)`) |

| Availability level (source example) | Potential downtime in a 24-hour day |
|-------------------------------------|-------------------------------------|
| 99.9% (three nines) | 86 seconds |
| 99% (two nines) | 864 seconds |

| Recommendation | Google Cloud products the source names |
|----------------|----------------------------------------|
| Multi-zone / multi-region | Spanner, Cloud SQL (HA), Cloud DNS, regional or global load balancers, Cloud Storage |
| Eliminate SPOFs | MIGs, load balancing, Cloud SQL HA, regional persistent disks |
| DR | Multi-regional storage services, persistent disk snapshots in multi-region locations |
| Managed services | Cloud SQL, Cloud Storage, Spanner, MIGs, GKE regional clusters, Managed Service for Apache Airflow |
| Automation | Terraform, Eventarc, Workflows, autoscaling, platform engineering |

## Notes

- Formula conditions: the source gives "1 − (1 − A) × (1 − B)" for parallelized services "because each service runs independently". That formula holds only when the two services are redundant (either one alone can serve the request) and fail independently. If a request needs results from both services, availability is A × B (98% in the source example), as for chained services. Correlated failures (a shared zone, region, or dependency) also lower the result. The same conditions apply to the "Parallelized" row of the table above.
- Cloud SQL HA topology: the source says "a topology that's near active-active, with read replicas across zones". The Cloud SQL documentation (https://docs.cloud.google.com/sql/docs/postgres/high-availability, retrieved 2026-11-30) states that the HA configuration "is made up of a primary instance and a standby instance" and that "In the event of an instance or zone failure, the standby instance becomes the new primary instance." Cloud SQL HA is active-passive: the standby takes over on failover. Read replicas are separate instances that you add yourself; the same page recommends that "if you have a primary instance in zone A and a standby instance in zone B, put a read replica in zone C". The "active-active topology" in the HA bullet above is a generalization; check each service's documentation. Cloud SQL is covered by gcp-databases-relational.
- Source inconsistency: the source says "overprovision capacity by a third more than the estimate" for three zones. If the provisioned capacity is spread evenly across three zones, losing one zone leaves two thirds of it: 2/3 x 4/3 = 8/9 of the estimate, which is not enough to carry the full estimated load. To carry the full estimated load after losing one of three zones, each zone must hold half of the estimate, so provision 1.5 times the estimate (50% more). Use the "a third more" figure only if the estimate already includes failover headroom.
- Source: https://docs.cloud.google.com/architecture/framework/perspectives/fsi/reliability (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: the source says "Regional MIGs and GKE regional clusters are resilient to zone outages"; the Compute Engine regional MIGs documentation (https://docs.cloud.google.com/compute/docs/instance-groups/regional-migs, retrieved 2026-11-30) states that after a zonal failure the remaining zones keep serving, but no new instances are added and none are redistributed unless autoscaling is set up. An implementer must configure autoscaling on a regional MIG and must not assume that capacity is replaced after a zone outage. Compute Engine MIGs are covered by gcp-compute.
- Source inconsistency: the source says "a topology that's near active-active, with read replicas across zones" with "a recovery point objective (RPO) between regions that's close to 0"; the Cloud SQL documentation (https://docs.cloud.google.com/sql/docs/postgres/intro-to-cloud-sql-disaster-recovery, retrieved 2026-11-30) states that Cloud SQL is a regional service, that cross-region replication is asynchronous so the cross-region failover RPO is likely non-zero, and that only a switchover with advanced disaster recovery on Cloud SQL Enterprise Plus restores roles with zero data loss. An implementer must not assume an RPO close to 0 between regions from the Cloud SQL HA feature alone and must measure replication lag. Cloud SQL is covered by gcp-databases-relational.
- Source inconsistency: the source says "Such services support a zero or near-zero recovery time objective (RTO) and recovery point objective (RPO)"; the Cloud SQL high availability documentation (https://docs.cloud.google.com/sql/docs/postgres/high-availability, retrieved 2026-11-30) states that during a Cloud SQL HA failover the instance is unavailable for about 60 seconds (which can differ by environment). An implementer must not assume a zero RTO for Cloud SQL HA and must size client retry and timeout behavior for about a minute of unavailability. Cloud SQL is covered by gcp-databases-relational.
- The source's two diagrams (aggregate availability for four services; chained versus parallelized services) are summarized only through the surrounding text.
- Managed Service for Apache Airflow (formerly Cloud Composer); the body keeps the source's name.
- The tables in Options / Props (except where they restate the source's example figures) summarize the source's prose; the source has no such tables.
- Product-level how-to belongs to `gcp-databases-relational` (Cloud SQL, Spanner), `gcp-storage`, `gcp-load-balancing`, `gcp-networking` (Cloud DNS), `gcp-compute` (MIGs, persistent disks), `gcp-gke`, `gcp-iac` (Terraform), `gcp-messaging-workflows` (Eventarc, Workflows).

## Related

- [fsi.md](./fsi.md)
- [fsi-operational-excellence.md](./fsi-operational-excellence.md)
- [fsi-performance-optimization.md](./fsi-performance-optimization.md)
