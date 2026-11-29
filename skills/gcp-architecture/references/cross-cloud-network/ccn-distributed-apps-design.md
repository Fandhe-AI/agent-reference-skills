---
source: https://docs.cloud.google.com/architecture/ccn-distributed-apps-design
---

# Cross-Cloud Network design for distributed applications

Overview of the Cross-Cloud Network design guide series. Cross-Cloud Network lets you distribute workloads and services across multiple cloud and on-premises networks and gives application developers and operators "the experience of a single cloud across multiple clouds". The architecture supports regional and global application stacks and is organized in three functional layers: network segmentation and connectivity, service networking, and network security.

## Signature / Usage

### Audience and series

- Intended for network architects and engineers who design and build distributed applications on Cross-Cloud Network.
- The solution uses and expands the established uses of hybrid and multicloud networking.
- The series: this overview, then network segmentation and connectivity, service networking, and network security (see Related).

### Functional layers

- **Network segmentation and connectivity**: the Virtual Private Cloud (VPC) segmentation structure and IP connectivity across VPCs and to external networks.
- **Service networking**: deployment of application services, which are load balanced and made available across projects and organizations.
- **Network security**: enforcement of security for intra-cloud and inter-cloud communications, using both built-in cloud security and network virtual appliances (NVAs).

### Network segmentation and connectivity

- Segmentation structure and connectivity are "the foundation of the design". The structure can be implemented with a consolidated or a segmented infrastructure.
- Choice of segmentation structure for the application VPCs depends on: the scale of application VPCs required, whether you plan to deploy perimeter firewalls in Cross-Cloud Network or externally, and the choice of central or distributed service publication.
- Both regional and global application stacks (the two application resiliency archetypes) are supported by the proposed segmentation structure with the inter-VPC connectivity pattern.
- Inter-VPC connectivity can be achieved with Network Connectivity Center, or with a combination of VPC Network Peering and HA VPN hub-and-spoke patterns.
- The DNS infrastructure design is defined in the context of the segmentation structure, independent of the connectivity pattern.

### Service networking

- Different application deployment archetypes lead to different service networking patterns. For Cross-Cloud Network design, focus on the multi-regional deployment archetype (an application stack runs independently in multiple zones across two or more regions).
- Multi-regional features useful for the design:
  - DNS routing policies route incoming traffic to the regional load balancers.
  - The regional load balancers distribute the traffic to the application stack.
  - Regional failover is implemented by re-anchoring the DNS mappings of the application stack with a DNS failover routing policy.
- Alternative: the global deployment archetype (a single stack built on global load balancers spanning multiple regions):
  - Load balancers distribute traffic to the region nearest the user.
  - Internet-facing frontends are global; internal-facing frontends are regional with global access, so they can be reached in failover scenarios.
  - Use geolocation DNS routing policies and DNS health checks on the internal service layers.
- Access to managed published services depends on the service. The private reachability models are modular and orthogonal to the application stack design. Use Private Service Connect or private services access, depending on the service. Service stacks can be regional or global to meet the required resiliency and access latency.

### Network security

- For workload security, "we recommend that you use firewall policies from Google Cloud".
- If security or compliance requires additional advanced capabilities, incorporate perimeter security firewalls by inserting Next-Generation Firewall (NGFW) NVAs.
- NGFW NVAs can be inserted in a single network interface (single-NIC mode) or over multiple network interfaces (multi-NIC mode), and can support security zones or CIDR-based perimeter policies.
- Cross-Cloud Network deploys perimeter NGFW NVAs by using a transit VPC and VPC routing policies.

## Options / Props

### VPC segmentation components

| Component | Purpose |
|---|---|
| Transit VPC | Handles external network connections and routing policies; can also provide connectivity between other VPCs |
| Services access VPCs | Contain access points to different services; the access points can be reached from other networks |
| Managed services VPCs | Contain services produced by other entities, made accessible via Private Service Connect or private services access |
| Application VPCs | Contain the workloads that make up the software services your organization creates and hosts itself |

## Notes

- Source: https://docs.cloud.google.com/architecture/ccn-distributed-apps-design (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Product-level setup of VPC, Network Connectivity Center, Cloud Interconnect, Cloud VPN, Private Service Connect and Cloud NGFW belongs to the `gcp-networking` skill; load balancer setup belongs to `gcp-load-balancing`.

## Related

- [connectivity-project-structure.md](./connectivity-project-structure.md)
- [service-networking-application-services.md](./service-networking-application-services.md)
- [security.md](./security.md)
- [ccn-nva-ra-architecture.md](./ccn-nva-ra-architecture.md)
