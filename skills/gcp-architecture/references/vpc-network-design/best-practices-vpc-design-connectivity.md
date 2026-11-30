---
source: https://docs.cloud.google.com/architecture/best-practices-vpc-design
---

# VPC Design Best Practices: Connecting VPC Networks, Service Connectivity, Hybrid Design

How to connect multiple VPC networks (Network Connectivity Center VPC spokes, VPC Network Peering, external routing, Cloud VPN, multi-NIC virtual appliances), how Private Service Connect provides service connectivity, and how to integrate hybrid connectivity into the VPC design. Part of the VPC best practices guide; see [best-practices-vpc-design-foundations.md](./best-practices-vpc-design-foundations.md) for the first part.

## Signature / Usage

### Connecting multiple VPC networks

#### Choose the VPC connection method that meets your cost, performance, and security needs
- After deciding on multiple VPC networks, connect them. VPC networks are isolated tenant spaces within Google's Andromeda SDN, with several ways to enable communication between them. The advantages and disadvantages are in the comparison table below.

#### Use NCC VPC spokes
- "We recommend that you use NCC VPC spokes when you need to connect VPC networks together." They allow address re-use across VPCs in the same project and organization or in a different project and organization.
- Preferred method because: the data plane is distributed, so there is no gateway bottleneck and traffic travels as if the VMs were in the same VPC network; inter-network connectivity across different organizations (VPCs as well as external networks); up to 250 VPC networks per hub; transitive reachability across VPCs of service access points; integrated inter-VPC Cloud NAT to enable IP address re-use across VPCs; defined network reachability rules using pre-set topologies and prefix filters.

#### Use VPC Network Peering if you need to insert NVAs or if your application doesn't support Private Service Connect
- Recommended when you need to insert network virtual appliances (NVAs) such as firewall VMs, for traffic traversing multiple VPC networks or for private connectivity to services not published by using Private Service Connect.
- Ensure the totals of resources for all directly connected peers don't exceed the limits on VM instances, number of peering connections, and internal forwarding rules.
- Peering connects two VPC networks internally over Google's SDN, whether or not in the same project or organization, merging control plane and flow propagation so forwarding characteristics are as if all VMs were in the same VPC network. All subnets, alias IP ranges, and internal forwarding rules are accessible, and each VPC network keeps its own distributed firewall. "VPC Network Peering is not transitive."

#### Use external routing if you don't need private IP address communication
- Use external routing with external IP addresses or a NAT gateway. A route to Google's default internet gateway is provisioned with priority 1000 when a VPC network is deployed; with it and an external IP address, VMs can send egress through the internet gateway. Services can also sit behind Google's public load-balancing offerings.
- Externally addressed VMs communicate with each other privately over Google's backbone regardless of region and Network Service Tiers. Use Google Cloud firewall rules to control external ingress.
- External routing is good for scaling, but "it's important to understand how public routing affects costs" (see the Network pricing documentation).

#### Use Cloud VPN to connect VPC networks that host service access points that are not transitively reachable over NCC
- HA VPN is a managed service connecting VPC networks through IPsec tunnels between sets of endpoints. With Cloud Routers in custom advertisement mode, you can enable transitive routing across VPC networks and hub-and-spoke topologies. Using Network Connectivity Center, HA VPN tunnels can serve as a transit network between on-premises networks.
- "Cloud VPN does not support large MTU."

#### Use virtual appliances to control traffic between VPC networks through a cloud device
- Multi-NIC VMs are common where VPC networks need additional security or services between them, because they let VM instances bridge communication between VPC networks.
- To deploy a VM into multiple VPC networks you must have the appropriate IAM permission for each network; the subnet IP ranges of the interfaces must not overlap.

### Service connectivity

- Private Service Connect lets consumers access services privately from inside their VPC network without a network-oriented deployment model, and lets producers host services in their own VPC networks and offer a private connection within or across organizations. It covers first-party and third-party managed services, "which eliminates the needs for subnet allocation for private services access and VPC Network Peering".
- Service-centric security model benefits: no shared dependencies; explicit authorization; line-rate performance.
- Types: endpoints (forwarding rules that give the consumer an IP address mapped to the service); backends (network endpoint groups (NEGs) letting consumers direct traffic to their load balancer before it reaches the service; with an HTTPS load balancer they can support certificates); interfaces (let the consumer and producer originate traffic, enabling bidirectional communication; usable in the same VPC network as endpoints and backends).
- Alternative: private services access, which lets consumers connect to producer services through VPC Network Peering. When using it, "we recommend that you consider IP allocation for each producer service, IP overlap, and shared quota."

### Hybrid design: connecting an on-premises environment

- After identifying the need for hybrid connectivity and choosing a solution for your bandwidth, performance, and security requirements, consider how to integrate it. Shared VPC removes the need for each project to replicate the solution; with Cloud Interconnect in a Shared VPC, all VMs regardless of region or service project can access the connection.

#### Use dynamic routing when possible
- Dynamic routing is available on all hybrid solutions (HA VPN, Classic VPN, Dedicated Interconnect, Partner Interconnect) and uses Cloud Router as a BGP speaker for dynamic eBGP routing. The Cloud Router is not in the data plane; it only creates routes in the SDN. Dynamic routing does not use tags, and the Cloud Router never re-advertises learned prefixes.
- Two modes per VPC network: regional (advertises only subnets co-resident in the Cloud Router's region) or global (advertises all subnets of the VPC network regardless of region, but penalizes routes advertised and learned outside the region, preserving regional symmetry by preferring a local interconnect; the penalty metric (MED) equals 200 + TTL in milliseconds between regions).

#### Static routing
- Only available on Classic VPN; sets a next-hop route pointing at a Cloud VPN tunnel. By default a static route applies to all VMs regardless of region; instance tags can limit it. Static routes apply globally within the VPC network with the same priority, so multiple tunnels in multiple regions to the same prefix with the same priority give 5-tuple hash-based ECMP across all tunnels; to optimize, create preferred in-region routes by referencing instance tags per region.
- To avoid egress through Google's default internet gateway, set a preferred default static route sending all traffic back on-premises through a tunnel.

#### Use a connectivity VPC network to scale a hub-and-spoke architecture with multiple VPC networks
- Configure centralized hybrid connectivity in one or more dedicated VPC networks, then add the hybrid connections and all VPC spokes to an NCC hub, with route exchange with VPC spokes enabled so static or dynamically learned routes are exported to the spokes.
- Alternatively use VPC Network Peering and custom advertised routes to share hybrid connections, "if you won't exceed resource limits and you require the use of NVAs".
- This centralized design contrasts with conventional deployment using VPN tunnels or VLAN attachments in each individual VPC network.

## Options / Props

### Comparison of VPC connection methods

|   | Advantages | Disadvantages |
|---|---|---|
| Network Connectivity Center VPC spokes | - Up to 250 active VPC spokes per hub. - Export filters. - Preset topologies. - Maximum per-VPC VM instance scale without separate peering group quotas. - Hub-administrator to spoke administrator workflow for cross-organizational VPC connectivity. - Private Service Connect connection propagation enables transitive reachability of Private Service Connect end-points across VPC spokes. - Plus all the benefits of VPC Network Peering. | - Source tags and source service accounts of the sending VM are not propagated across sNCC. - Limited NVA insertion options. - Inter-VPC transit costs. |
| VPC Network Peering | - Easy to configure. - Low management overhead. - High bandwidth. - Low egress charges (same as single VPC network). - Each VPC network maintains its own distributed firewall. - Each VPC network maintains its own IAM accounts and permissions. | - Non-transitive. - Scaling numbers are bound to the *aggregate* group of peered VPC networks. This includes the number of VMs, routes, and internal forwarding rules. - Requires non-overlapping address space. - Static and dynamic routes are not propagated. - Source tags and source service accounts of the sending VM are not propagated across VPC Network Peering. |
| External routing (public IP or NAT gateway) | - No configuration needed. - Full isolation between VPC networks. - Overlapping IP address space is possible. - High bandwidth. | - Egress charges for VMs within the same zone are higher than for other options, such as VPC Network Peering. - VMs need to be exposed using external IP addresses. - No firewalling using private IP addresses. - Static and dynamic routes are not propagated. - Source tags and source service accounts of the sending VM are not honored by peered networks. |
| Cloud VPN | - Cloud VPN enables transitive topologies for hub and spoke. - Scalable through ECMP. - 99.99% service availability SLA on HA VPN. | - Management overhead. - Billed at internet egress rates. - Slightly higher latency. - Limited throughput per tunnel. - Lower MTU because of additional tunnel encapsulation. - Source tags and source service accounts of the sending VM are lost across the tunnel. |
| Multiple network interfaces (Multi-NIC) | - Scalable through managed instance groups and ECMP routes across instances. - Individual VMs have bandwidth limits. | - Limited number of interfaces per VM instance. - You have to manage the VM instances yourself. |

### Private Service Connect types

| Type | How it is deployed | What it gives |
|---|---|---|
| Endpoints | Forwarding rules | Consumer gets an IP address mapped to the Private Service Connect service |
| Backends | Network endpoint groups (NEGs) | Consumers direct traffic to their load balancer before the service; certificate support with an HTTPS load balancer |
| Interfaces | Interfaces | Consumer and producer originate traffic (bidirectional); usable in the same VPC as endpoints and backends |

### Cloud Router routing modes

| Mode | Advertises | Notes |
|---|---|---|
| Regional | Only subnets in the Cloud Router's region | Not stated in the source |
| Global | All subnets of the VPC network regardless of region | Routes advertised and learned outside the region are penalized with MED = 200 + TTL in milliseconds between regions |

## Notes

- Source inconsistency: the VPC Network Peering row says "Static and dynamic routes are not propagated." That is the default, not a fixed limit. The VPC Network Peering documentation (https://docs.cloud.google.com/vpc/docs/vpc-peering, retrieved 2026-11-30) states that "VPC Network Peering does not provide transitive routing": if `net-a` peers with both `net-b` and `net-c`, there is no connectivity between `net-b` and `net-c`. It also states that a network administrator "controls the export of that network's static and dynamic routes---together---by using the `--export-custom-routes` flag", and that the peer "controls the import of those static and dynamic routes by using the `--import-custom-routes` flag". For a peered VPC network to reach an on-premises network connected to the local network through Cloud VPN, Cloud Interconnect, or a Router appliance, the local network enables custom route export and the peer enables custom route import. For the reverse path, the page states that the local network "must configure Cloud Router custom advertisement mode" and that "The content of those custom advertised routes must include the subnet IP address ranges of the peered VPC network." Non-transitivity means two networks that each peer with a third cannot reach each other through it; static and dynamic routes can still be exchanged across one peering when you configure it. VPC Network Peering is covered by gcp-networking.
- The Private Service Connect types and Cloud Router routing modes tables in Options / Props summarize the source's prose; the source has no such tables.
- Network Connectivity Center, VPC Network Peering, Cloud VPN, Cloud Interconnect, Cloud Router, and Private Service Connect setup belongs to the `gcp-networking` skill; Cross-Cloud Network design is a separate category of this skill.
- Source: https://docs.cloud.google.com/architecture/best-practices-vpc-design (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: the source says "99.99% service availability SLA on HA VPN"; the Cloud VPN documentation (https://docs.cloud.google.com/network-connectivity/docs/vpn/concepts/overview, retrieved 2026-11-30) states that HA VPN has a 99.99% SLA for most topologies with a few exceptions, and that an HA VPN gateway with only one active interface and one external IP address gets no availability SLA. An implementer must not assume the 99.99% SLA for every HA VPN configuration and must use a topology that qualifies for it. Cloud VPN is covered by gcp-networking.
- Classic VPN: dynamic routing (BGP) for Classic VPN tunnels was deprecated on August 1, 2025; new Classic VPN tunnels with BGP cannot be created since that date, and existing, unmodified tunnels with BGP continue to pass traffic but without an availability SLA (https://docs.cloud.google.com/network-connectivity/docs/vpn/deprecations/classic-vpn-deprecation, retrieved 2026-11-30); HA VPN is the only path for BGP in Cloud VPN, which is covered by gcp-networking.
- Source inconsistency: the source says "Dynamic routing is available on all hybrid solutions, including HA VPN, Classic VPN, Dedicated Interconnect, and Partner Interconnect"; the Cloud VPN Classic VPN deprecation documentation (https://docs.cloud.google.com/network-connectivity/docs/vpn/deprecations/classic-vpn-deprecation, retrieved 2026-11-30) states that new Classic VPN tunnels with dynamic routing (BGP) cannot be created since August 1, 2025, and that existing ones have no availability SLA. An implementer must use HA VPN for BGP and must not plan new dynamic routing on Classic VPN. Cloud VPN is covered by gcp-networking.
- Source inconsistency: the source says "NCC VPC spokes allow for address re-use across VPCs in the same project and organization or in a different project and organization"; the Network Connectivity Center VPC spokes documentation (https://docs.cloud.google.com/network-connectivity/docs/network-connectivity-center/concepts/vpc-spokes-overview, retrieved 2026-11-30) states that auto mode VPC networks are not supported as VPC spokes and that inter-VPC NAT is a VPC spokes feature that VPC Network Peering does not offer. An implementer must convert an auto mode network to custom mode (which cannot be undone) before adding it as a spoke, and must not assume address re-use works without inter-VPC NAT. Network Connectivity Center is covered by gcp-networking.

## Related

- [best-practices-vpc-design-foundations.md](./best-practices-vpc-design-foundations.md)
- [best-practices-vpc-design-security-services.md](./best-practices-vpc-design-security-services.md)
- [best-practices-vpc-design-visibility-reference.md](./best-practices-vpc-design-visibility-reference.md)
