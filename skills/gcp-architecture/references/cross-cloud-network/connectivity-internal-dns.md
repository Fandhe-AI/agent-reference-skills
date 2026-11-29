---
source: https://docs.cloud.google.com/architecture/ccn-distributed-apps-design/connectivity
---

# Cross-Cloud Network connectivity: internal connectivity, inter-VPC patterns and DNS

Third part of the Cross-Cloud Network connectivity guide: how external connectivity in the transit VPC is made available to other VPC networks (Network Connectivity Center or VPC Network Peering), and the DNS infrastructure design for hybrid environments.

## Signature / Usage

### Internal connectivity and VPC networking (general structure)

- With external and hybrid connectivity configured, resources in the transit VPC can reach external networks; the next step is making this connectivity available to resources hosted in other VPC networks.
- The transit VPC terminates external connections and hosts a Cloud Router in every region; each Cloud Router receives routes from its external peers over the NNIs in each region. Application VPCs connect to the transit VPC to share external connectivity, and the transit VPC functions as hub for the spoke VPCs, which can host applications, services, or both.
- "For optimal performance and scalability with the built-in cloud networking services, VPCs should be connected by using NCC." NCC provides:
  - Transitive access to Private Service Connect L4 and L7 endpoints and their associated services.
  - Transitive access to on-premise networks learned over BGP.
  - VPC network scale of 250 networks per hub.
- If you want to insert network virtual appliances (NVAs) for firewalling or other network functions, "you have to use VPC Network Peering". Perimeter firewalls can remain on external networks. If NVA insertion is a requirement, use the inter-VPC connectivity with VPC Network Peering pattern.
- Configure DNS forwarding and peering in the transit VPC as well.

### Inter-VPC connectivity with NCC

- "We recommend" that application VPCs, transit VPCs and services-access VPCs all connect using NCC VPC spokes.
- Deploy service consumer access points in services-access VPCs when they must be reachable from other networks (other VPCs or external networks). You can deploy them in application VPCs if they only need to be reached from within that application VPC.
- To give access to services behind private services access: create a services-access VPC connected to a transit VPC using HA VPN, then connect the managed services VPC to the services-access VPC. The HA VPN enables transitive routing from other networks.
- The design combines two connectivity types:
  - **NCC**: connectivity between transit VPCs, application VPCs and services-access VPCs hosting Private Service Connect endpoints.
  - **HA VPN inter-VPC connections**: transitive connectivity for private services access subnets hosted on services-access VPCs. These services-access VPCs "shouldn't be added as a spoke of the NCC hub".
- When combining them, plan for: redistribution of VPC Network Peering and NCC peer subnets into dynamic routing (to the services-access VPC over HA VPN and to external networks over hybrid interconnections); multi-regional routing; propagation of dynamic routes into VPC Network Peering and NCC peering.
- Components: external network; transit VPC network (hub project; lands connections from on-premises and other CSPs and serves as transit path); app VPCs; consumer VPC for private services access; managed services VPC; consumer VPC for Private Service Connect.
- Use NCC to connect the application VPCs to the Cloud Interconnect VLAN attachments and HA VPN instances in the transit VPCs. Make all VPCs spokes of the NCC hub and the VLAN attachments and HA VPNs hybrid spokes of the same hub. Use the default NCC mesh topology for communication among all spokes (VPC and hybrid); this also enables communication between application VPCs subject to Cloud NGFW policies.
- Any consumer service VPCs connected over HA VPN "must not be spokes of the NCC hub". Private Service Connect endpoints can be deployed in NCC VPC spokes and don't need an HA VPN connection for cross-VPC transitivity when using NCC.

### Inter-VPC connectivity with VPC Network Peering

- When published service consumer access points are deployed in a services access VPC, "we recommend" that application VPCs connect to the transit VPC with VPC Network Peering and the services-access VPCs connect to the transit VPC over HA VPN. The transit VPC is the hub; consumer access points for private service endpoints sit in a services access VPC.
- The design combines **VPC Network Peering** (transit VPC to application VPCs) and **HA VPN inter-VPC connections** (transitive connectivity between services-access VPCs and the transit VPC).
- Plan for: redistribution of VPC peer subnets into dynamic routing (to the services-access VPC over HA VPN and to external networks over hybrid connections); multi-regional routing; propagation of dynamic routes into VPC peering.
- Components: customer location; metro (one or more Cloud Interconnect edge availability domains); hub project; transit VPC; app host projects and VPCs; services-access VPC; managed services VPC.
- When application VPCs need to communicate with each other, connect them to a Network Connectivity Center hub as VPC spokes for connectivity among all VPCs in the hub. Subgroups of communication can be created with multiple NCC hubs; restrictions among endpoints in a hub can be achieved with firewall policies.
- East-west workload security between application VPCs can use Cloud Next Generation Firewall.
- Detailed guidance and blueprints: Hub-and-spoke network architecture (https://docs.cloud.google.com/architecture/deploy-hub-spoke-vpc-network-topology).

### DNS infrastructure design

- In a hybrid environment, Cloud DNS or an external (on-premises or CSP) provider can handle a lookup. External DNS servers are authoritative for external zones, Cloud DNS for Google Cloud zones. DNS forwarding "must be enabled bidirectionally" between Google Cloud and external networks, and firewalls must allow the DNS resolution traffic.
- If a Shared VPC is used for the services-access VPC, where administrators of different application service projects instantiate their own services, use cross-project binding of DNS zones, which enables segmentation and delegation of the DNS namespace to service project administrators.
- In the transit case (external networks communicating with other external networks through Google Cloud), external DNS zones should forward requests directly to each other. Cross-Cloud Network provides connectivity for the DNS requests and replies, but, as the source words it, "Google Cloud DNS is involved in forwarding any of the DNS resolution traffic between zones in external networks" (see Notes). Firewall rules enforced in Cross-Cloud Network must allow DNS resolution traffic between the external networks.
- The DNS design works with any of the hub-and-spoke connectivity configurations. Design flow:
  1. **On-premises DNS**: authoritative for on-premises zones; forward Google Cloud DNS names to the Cloud DNS inbound forwarding IP address created by an inbound server policy in the hub VPC.
  2. **Transit VPC - DNS egress proxy**: advertise the Google DNS egress proxy range `35.199.192.0/19` to the on-premises network using the Cloud Routers; outbound DNS requests from Google to on-premises are sourced from this range.
  3. **Transit VPC - Cloud DNS**: configure an inbound server policy for inbound requests from on-premises, and a forwarding zone (for on-premises names) targeting on-premises DNS servers.
  4. **Services-access VPC - Cloud DNS**: a services DNS peering zone (for on-premises names) with the hub VPC as peer network; services DNS private zones in the services host project attached to the services Shared VPC, application Shared VPC and hub VPC.
  5. **App host project - Cloud DNS**: an App DNS peering zone for on-premises names with the hub VPC as peer network; App DNS private zones in the App host project attached to the application VPC, services Shared VPC and hub VPC. This lets all hosts (on-premises and in all service projects) resolve the App DNS names.

## Options / Props

| Inter-VPC pattern | Use when | Connects | Trade-offs / constraints |
|---|---|---|---|
| NCC (VPC spokes + hybrid spokes) | Default recommendation for performance and scalability | Application, transit and services-access VPCs (PSC endpoints) as spokes of one hub; VLAN attachments and HA VPNs as hybrid spokes | Transitive PSC L4/L7 endpoint access; transitive on-premises routes learned over BGP; 250 VPC networks per hub; private services access subnets need HA VPN to a services-access VPC that is not an NCC spoke |
| VPC Network Peering + HA VPN | NVA insertion is required | Application VPCs peer with the transit VPC; services-access VPCs connect to transit VPC over HA VPN | Application-to-application traffic can be added with an NCC hub of VPC spokes |

## Notes
- Source inconsistency: the transit-case paragraph says "the external DNS zones should be configured to forward requests directly to each other" and then "but Google Cloud DNS is involved in forwarding any of the DNS resolution traffic between zones in external networks"; the two statements conflict (the "but" suggests a missing "not"). This page keeps the source's wording.

- The table in Options / Props summarizes the source's prose; the source has no such table.
- Source: https://docs.cloud.google.com/architecture/ccn-distributed-apps-design/connectivity (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Product setup of Network Connectivity Center, VPC Network Peering, HA VPN and Cloud DNS belongs to the `gcp-networking` skill.

## Related

- [connectivity-project-structure.md](./connectivity-project-structure.md)
- [connectivity-external-hybrid.md](./connectivity-external-hybrid.md)
- [service-networking-application-services.md](./service-networking-application-services.md)
- [security.md](./security.md)
