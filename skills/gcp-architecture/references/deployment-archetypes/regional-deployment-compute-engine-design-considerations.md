---
source: https://docs.cloud.google.com/architecture/regional-deployment-compute-engine
---

# Regional deployment on Compute Engine (security, reliability, cost, operations, performance)

Design considerations of the regional Compute Engine reference architecture, organized by Well-Architected Framework area. The source states the guidance isn't exhaustive and that further design factors and trade-offs may apply depending on your requirements and products.

## Signature / Usage

### Security, privacy, and compliance

- **Protection against external threats**: to protect against threats like DDoS attacks and cross-site scripting (XSS), use Google Cloud Armor security policies (sets of rules with conditions and actions; for example deny traffic from a specific IP address or CIDR range; preconfigured WAF rules are also available).
- **External access for VMs**: the VMs don't need inbound access from the internet. "Don't assign external IP addresses to the VMs." Resources with only internal IPs can still reach certain Google APIs and services via Private Service Connect or Private Google Access. For secure outbound connections from resources with only private IPs use Secure Web Proxy or Cloud NAT.
- **Service account privileges**: instead of the default service accounts, "we recommend that you create dedicated service accounts and specify the resources that the service account can access." The default service account has a broad range of permissions, some possibly unnecessary.
- **SSH security**: implement Identity-Aware Proxy (IAP) and Cloud OS Login API. IAP controls network access based on user identity and IAM policies; OS Login API controls Linux SSH access based on user identity and IAM policies.
- **Network security**: "you must configure appropriate Cloud Next Generation Firewall (NGFW) policies" to control traffic between the resources.
- **More**: platform-level best practices in the Enterprise foundations blueprint and the Well-Architected Framework security, privacy and compliance pillar.

### Reliability

- **Infrastructure outages**:
  - If an individual component fails, the application can process requests if at least one functioning component with adequate capacity exists in each tier (for example, the load balancer forwards to other web server instances; if a VM crashes, the MIG recreates it automatically).
  - On a zone outage the load balancer isn't affected (regional resource). Individual VMs might be affected, but the application remains available because the VMs are in a regional MIG, which creates new VMs automatically to maintain the configured minimum. After Google resolves the outage, verify the application runs as expected in all zones.
  - If all zones have an outage or a region outage occurs, the application is unavailable; wait for Google to resolve it, then verify. To reduce downtime, keep a passive (failover) replica of the stack in another region, activate it and use DNS routing policies to route traffic to its load balancer. For robustness against region outages consider a multi-regional architecture.
- **MIG autoscaling**: for stateless MIGs specify target utilization metrics such as average CPU utilization; schedule-based autoscaling is also available. Stateful MIGs can't be autoscaled.
- **MIG size limit**: consider the default and maximum limits on the number of VMs in a MIG.
- **VM autohealing**: configure application-based health checks in the MIG autohealing policy; if the application on a VM isn't responding, the MIG repairs the VM.
- **VM placement**: VMs are spread across zones. To improve robustness further, create a spread placement policy and apply it to the MIG template so the MIG places VMs within each zone on different physical hosts.
- **VM capacity planning**: create *reservations* for assured capacity in a specific zone for a specified number of VMs of a machine type; a reservation can be specific to a project or shared across projects.
- **Stateful storage**: best practice is to avoid stateful local disks. If required, configure persistent disks as stateful so data is preserved when VMs are repaired or recreated. "We recommend that you keep the boot disks stateless."
- **Data durability**:
  - Backup and DR Service creates, stores and manages VM backups in the original, application-readable format; you can restore directly from long-term backup storage.
  - Snapshots capture the point-in-time state of Persistent Disk volumes; stored redundantly in multiple regions with automatic checksums; incremental by default; stored in a configurable Cloud Storage location.
  - Regional Persistent Disk or Hyperdisk Balanced High Availability keep data available during a zone outage; data is replicated synchronously between two zones in the region.
  - Managed database services such as Cloud SQL back up automatically per your retention policy; supplement with logical backups as needed. For a third-party database, use regional Cloud Storage buckets for backups and transaction logs (low-cost, redundant across zones).
- **Database availability**:
  - Cloud SQL in HA configuration fails over automatically to the standby; no need to change the database endpoint IP address.
  - A self-managed database on a VM needs an internal load balancer or other mechanism so the application can reach another database if the primary is unavailable, plus a mechanism to identify primary failures and a failover process (for example an observer instance). Configure failover rules to avoid a split-brain situation and unnecessary failover.
- **More**: Google Cloud infrastructure reliability guide; Patterns for scalable and resilient apps; Designing resilient systems; Well-Architected Framework reliability pillar.

### Cost optimization

- **VM machine types**: use machine type recommendations; for predictable requirements use custom machine types.
- **VM provisioning model**: for fault-tolerant applications, Spot VMs can significantly reduce cost for the application and web tiers, but Compute Engine might preemptively stop or delete them to reclaim capacity. Suitable for batch jobs that tolerate preemption and have no high-availability requirements. When capacity in a zone is limited, MIGs might not be able to scale out to the target size until capacity returns.
- **VM resource utilization**: autoscaling of stateless MIGs handles traffic increases and reduces cost when demand is low; stateful MIGs can't be autoscaled.
- **Third-party licensing**: bring your own licenses (BYOL) can reduce cost (for example a custom Windows BYOL image instead of a premium image). With BYOL: provision CPU cores independently of memory using custom machine types, and reduce vCPUs per core from 2 to 1 by disabling simultaneous multithreading (SMT). A third-party database like SQL Server on VMs incurs license costs; a managed service such as Cloud SQL includes license costs in the service charges.
- **More**: Well-Architected Framework cost optimization pillar.

### Operational efficiency

- **VM configuration updates**: create a new instance template and apply it to the MIG; the MIG updates VMs by the method you choose, automatic or selective, based on availability and operational efficiency needs.
- **VM images**: "instead of using Google-provided public images, we recommend that you create and use custom OS images" that contain the needed configuration and software; group them in a custom image family (always points to the most recent image). Regularly update custom images with OS vendor security updates and patches.
- **Deterministic instance templates**: if templates include startup scripts that install third-party software, the scripts must explicitly specify installation parameters such as the software version (for example the exact `apache2` version) so VMs are consistent.
- **More**: Well-Architected Framework operational excellence pillar.

### Performance optimization

- **Compute performance**: choose an appropriate machine type from the predefined and customizable machine types.
- **VM multithreading**: each vCPU is a single hardware multithread; by default two vCPUs share a physical core. For highly parallel or floating point workloads (such as genetic sequence analysis and financial risk modeling), reducing threads per core can improve performance. It might have licensing implications for some third-party software, like databases.
- **Network Service Tiers**: Premium Tier delivers traffic on Google's global backbone for minimal packet loss and low latency; Standard Tier delivers traffic through peering, ISPs or transit networks at the edge PoP closest to the region of the workload. "To optimize performance, we recommend using Premium Tier. To optimize cost, we recommend using Standard Tier."
- **Network performance**: for low inter-VM latency within the application and web tiers, create a compact placement policy and apply it to the MIG template. A compact policy improves inter-VM network performance while a spread policy improves availability; when creating a compact policy you can specify how far apart VMs must be placed. Compute Engine has a per-VM egress bandwidth limit that depends on machine type and routing; for certain machine types, Tier_1 networking gives a higher maximum egress bandwidth.
- **More**: Well-Architected Framework performance optimization pillar.

## Notes

- Source: https://docs.cloud.google.com/architecture/regional-deployment-compute-engine (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The source links the "Enterprise foundations blueprint". Per the official page: "The *enterprise foundations blueprint* (formerly known as the *security foundations blueprint*) is intended for architects, security practitioners, and" (https://docs.cloud.google.com/architecture/blueprints/security-foundations). The URL path still uses `security-foundations`.
- The "Don't assign external IP addresses" recommendation applies to this architecture's VMs, which the source says don't need inbound internet access.
- Product setup belongs to gcp-compute (MIGs, placement, reservations, images), gcp-security (Cloud Armor, IAP), gcp-networking (Cloud NGFW, Cloud NAT, Secure Web Proxy), gcp-storage, gcp-databases-relational.

## Related

- [regional-deployment-compute-engine.md](./regional-deployment-compute-engine.md)
- [regional.md](./regional.md)
