---
source: https://docs.cloud.google.com/architecture/hybrid-multicloud-secure-networking-patterns/design-considerations
---

# Hybrid and multicloud networking design considerations

Factors that influence the architecture of a hybrid and multicloud network: connectivity options, Google Cloud projects and VPC networks, DNS resolution and cloud network security. Assess them collectively, not in isolation.

## Signature / Usage

### Hybrid and multicloud connectivity

Connections link on-premises, Google Cloud and other cloud environments and carry all inter-environment traffic, so bandwidth, latency, packet loss or jitter problems directly affect applications. Evaluate options against: network performance, security, cost, reliability and SLA, scalability.

- Internet-based connectivity using public IP addresses:
  - Transfer data over the internet using the public external IP addresses of an instance, ideally with application layer encryption in transit.
  - Secure connectivity over APIs with TLS over the public internet; requires the application or target APIs to be publicly reachable from the internet and the application to perform the encryption in transit.
- Private secure connectivity over the public internet using Cloud VPN or customer-managed VPN gateways, including network virtual appliances (NVA) such as software-defined WAN (SD-WAN) solutions from Google Cloud partners (available on Google Cloud Marketplace).
- Private connectivity over a private transport using Cloud Interconnect (Dedicated Interconnect or Partner Interconnect): "more deterministic performance" and has an SLA. If encryption in transit is required at the network connectivity layer, use HA VPN over Cloud Interconnect or MACsec for Cloud Interconnect.
- Cross-Cloud Interconnect: private and secure connectivity between Google Cloud and supported cloud service providers in certain locations. Line-rate performance with high availability options of 99.9% and 99.99%, which helps lower TCO without the complexity and cost of managing infrastructure. Supports MACsec for Cloud Interconnect encryption if encryption in transit is required at the connectivity layer.
- Consider Network Connectivity Center (NCC) when it fits your use case: an orchestration framework providing connectivity among spoke resources (VPC networks, router appliances, hybrid connections) connected to a central management resource called a hub. An NCC hub supports either VPC spokes or hybrid spokes. To facilitate route exchange with Cloud Router, NCC enables integration of third-party network virtual appliances, including third-party SD-WAN routers supported by Google Cloud NCC partners.
- For selecting a product see Choosing a Network Connectivity product; for multicloud see Patterns for connecting other cloud service providers with Google Cloud.

### Google Cloud projects and VPC networks

- The patterns can be used with single or multiple projects where supported. A project contains related services and workloads in a single administrative domain and is the basis for: creating, enabling and using services; managing service APIs; enabling billing; adding and removing collaborators; managing permissions.
- A project can contain one or more VPC networks. The organization or application structure should determine single versus multiple projects and how to use VPCs (see Decide a resource hierarchy for your Google Cloud landing zone).
- Factors influencing single VPC, multiple VPCs, or a shared VPC with one or multiple projects:
  - Organizational resource hierarchies.
  - Network traffic, communication and administrative domain requirements between workloads.
  - Security requirements (for example Layer 7 firewall inspection by third-party NVAs in the path between certain networks or applications).
  - Resource management (an administrative model where the network operation team manages networking resources can require workload separation at the team level).
  - VPC use decisions: shared VPC networks across projects avoid maintaining many individual VPC networks per workload or team and enable centralized management of host VPC networking (peering, subnet, Cloud Firewall and permission configuration).
- Sometimes more than one VPC (or shared VPC) network is needed to meet scale requirements without exceeding resource limits of a single VPC (see Deciding whether to create multiple VPC networks).

### DNS resolution

- DNS must be extended and integrated between environments where communication is permitted, for seamless communication and private DNS resolution.
- Use DNS peering and DNS forwarding: DNS forwarding zones to query on-premises DNS servers, inbound DNS server policies to allow queries from on-premises environments, and DNS peering to forward DNS requests within Google Cloud environments.
- See Best practices for Cloud DNS and reference architectures for hybrid DNS; for redundancy mechanisms see "It's not DNS: Ensuring high availability in a hybrid cloud environment"; a demonstration of multicloud private DNS between AWS and Google Cloud is referenced.

### Cloud network security

- Cloud network security is a foundational layer of cloud security, embedding security monitoring, threat prevention and network security controls to manage the risks of the dissolving network perimeter.
- The standard on-premises approach is a distinct perimeter between the internet edge and the internal network, with multi-layered preventive systems (physical firewalls, routers, intrusion detection systems). In the cloud it is still applicable in certain use cases but "not enough" alone for the scale and dynamic nature of cloud workloads (autoscaling, containerized workloads).
- A hybrid cloud architecture "calls for a security strategy that goes beyond replicating the on-premises approach"; replicating it can limit design flexibility and potentially expose the cloud environment to threats. First identify the available cloud-first network security capabilities that meet your requirements; you might combine them with third-party solutions from Google Cloud technology partners such as NVAs.
- Multicloud: identify the services and capabilities each provider offers to design a consistent architecture; "we recommend, in all cases, that you use a unified security posture that has visibility across all environments."
- Consider defense-in-depth principles for hybrid cloud environments.
- Design with network security in mind from the start and incorporate all required capabilities in the initial design, to avoid major redesign later.
- Cloud security isn't limited to networking: apply it throughout the application development lifecycle and stack, ideally with multiple layers of protection (defense in depth) and security visibility tools (see the Security, privacy, and compliance pillar of the Well-Architected Framework). Adopt a comprehensive approach and continuously assess and refine the security strategy.

## Options / Props

| Connectivity option | Characteristics from the source |
|---------------------|---------------------------------|
| Internet with public IPs / TLS over APIs | Application performs encryption in transit; APIs must be publicly reachable for the API option |
| Cloud VPN / customer-managed VPN gateways / NVA (SD-WAN) | Private secure connectivity over the public internet |
| Cloud Interconnect (Dedicated / Partner) | More deterministic performance, SLA; HA VPN over Cloud Interconnect or MACsec for encryption |
| Cross-Cloud Interconnect | Between Google Cloud and supported CSPs in certain locations; line-rate; 99.9% and 99.99% availability options; MACsec |
| Network Connectivity Center | Hub and spokes (VPC spokes or hybrid spokes); third-party NVA / SD-WAN router integration |

## Notes

- Source inconsistency: the source says "A NCC hub supports either VPC spokes or hybrid spokes"; the Network Connectivity Center documentation (https://docs.cloud.google.com/network-connectivity/docs/network-connectivity-center/concepts/overview, retrieved 2026-11-30) states that VPC spokes can import dynamic routes from hybrid spokes of the same hub, so one hub can connect both VPC spokes and hybrid spokes; the constraints it names are per spoke (for example, a single hybrid spoke cannot mix Router appliance VMs, VPN tunnels and VLAN attachments, hybrid spokes must be in the same project as the hub, and all backing resources of site-to-site spokes connected to one hub must be in the same VPC network). Do not read the sentence as forbidding VPC and hybrid spokes on one hub. Network Connectivity Center is covered by gcp-networking.
- Product setup belongs to `gcp-networking` (Cloud VPN, Interconnect, Cloud DNS, NCC, Cloud NAT) and `gcp-foundation` (resource hierarchy).
- Source inconsistency: the source says Cloud Interconnect "has an SLA" and Cross-Cloud Interconnect has "high availability options of 99.9% and 99.99%"; the Cloud Interconnect documentation (https://docs.cloud.google.com/network-connectivity/docs/interconnect/concepts/overview, retrieved 2026-11-30) states that the 99.9% and 99.99% SLAs apply only to prescribed redundant topologies (for example connections in different edge availability domains or metros) and that a connection group without an intended reliability level has no SLA. Do not assume a single connection is covered by an SLA; design the topology that matches the SLA you need. Cloud Interconnect is covered by gcp-networking.
- The table in Options / Props summarizes the source's prose; the source has no such table.
- Source: https://docs.cloud.google.com/architecture/hybrid-multicloud-secure-networking-patterns/design-considerations (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [hybrid-multicloud-secure-networking-patterns.md](./hybrid-multicloud-secure-networking-patterns.md)
- [general-best-practices.md](./general-best-practices.md)
- [patterns-for-connecting-other-csps-with-gcp.md](./patterns-for-connecting-other-csps-with-gcp.md)
