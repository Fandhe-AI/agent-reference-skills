---
source: https://docs.cloud.google.com/architecture/ccn-distributed-apps-design/ccn-nva-ra
---

# Cross-Cloud Network with NVAs reference architecture: architecture and design considerations

Reference architecture for a Cross-Cloud Network hub-and-spoke topology that uses network virtual appliances (NVAs) to pass traffic: components, the four connections, the traffic flows, products used, design alternatives, and design considerations. The deployment steps are in the sibling page.

## Signature / Usage

### Scope and assumptions

- Audience: network administrators who build network connectivity and cloud architects who plan workload deployment; assumes basic understanding of routing, internet connectivity and the NVA software, and familiarity with the Cross-Cloud Network design guide.
- Supports multiple external connections to on-premises or CSP locations and multiple workload VPC networks.
- Assumes a single-region deployment. For more than one region, use the "Design alternatives" guidance (regional affinity, no automatic regional failover). For automatic regional failover, use "NCC Cross-Cloud Network with NVAs and regional failover" (https://docs.cloud.google.com/architecture/ccn-distributed-apps-design/ccn-ncc-nva).
- NVAs are placed in all flows except those within and between workload VPC networks. Flows can skip the NVAs by adding appropriate skip policy-based routes. Only flows between the external network and the services-access VPC need NVAs, because all other flows can be inspected by Cloud Next Generation Firewall.

### Connections descriptions

- **Connection 1: external networks to the routing VPC** over Cloud Interconnect or HA VPN; Cloud Routers in the routing VPC and external routers exchange routes using BGP.
  - External routers announce external subnets to the routing VPC Cloud Routers; route preference can be expressed with BGP metrics and attributes.
  - Cloud Routers in the routing VPC advertise prefixes in Google Cloud's VPCs to the external networks. These routes "must be announced by using Cloud Router custom route announcements".
- **Connection 2: routing VPC to services-access VPC** over HA VPN; routes exchanged by BGP between regional Cloud Routers.
  - Routing VPC HA VPN Cloud Routers announce external network prefixes, workload VPCs and other services-access VPCs to the services-access VPC Cloud Router (custom route announcements required).
  - The services-access VPC announces its subnets and the subnets of attached managed services VPC networks to the routing VPC (managed services VPC routes must use custom route announcements).
- **Connection 3: routing VPC to workload VPCs** using VPC Network Peering, allowing workload VPCs to communicate with the other networks connected to the routing VPC (external and services-access). The workload VPC automatically exports subnets to the routing VPC.
- **Connection 4: between workload VPCs** using NCC VPC spokes of the same hub; traffic goes directly between the networks and doesn't transit the routing VPC.

### Traffic flows

- The source describes the flows enabled by this reference architecture in a table (see Options / Props): external network and services-access VPC network in both directions, external network and workload VPC network in both directions, workload VPC network to services-access VPC network and back, and workload VPC network to workload VPC network.
- Workload-to-workload traffic "doesn't pass through the NVAs".

### Design alternatives

For a multi-region deployment, provide regional affinity by specifying in the policy-based route: the source CIDR range of a relevant subnet and the IP address of the relevant NVA load balancer. Regional failover is provided by manually adjusting routes or by using scripts.

### Design considerations

#### Security and compliance

- For compliance reasons you might deploy Cloud Interconnect in a single region only; to keep all traffic in one region, use a 99.9% topology (see Establish 99.9% availability for Dedicated Interconnect / Partner Interconnect).
- Use Cloud Next Generation Firewall to secure traffic between workload VPC networks.
- If you require L7 traffic inspection, enable the intrusion detection and prevention service (optionally with TLS inspection support) to block malicious activity. It supports vulnerability, anti-spyware and antivirus protection, and works by creating Google-managed zonal firewall endpoints that use packet intercept technology, without route re-architecture. Cloud NGFW Enterprise "incurs zonal firewall endpoint and data processing charges" (see https://cloud.google.com/firewall/pricing).
- Enable Google Threat Intelligence for firewall policy rules; use Geolocation objects to allow traffic only from allowed countries and block embargoed countries.
- Enable logging and monitoring as appropriate; use VPC Flow Logs for traffic insights; use Cloud IDS for additional insight.
- If NVAs must connect to internet locations to download updates, configure Cloud NAT in the internet access VPC network.
- To let external-network clients reach Google APIs directly, create a policy-based route in the routing VPC: source range an aggregate range for your external network; destination range `199.36.153.4/30`; next hop `default-internet-gateway`.
- To let Google Cloud VMs reach Google APIs over private connections:
  1. In each VPC network, enable Private Google Access.
  2. In each workload network, create a policy-based route: source range the workload VPC subnet range; destination range `199.36.153.4/30`; next hop `default-internet-gateway`.
  3. Create a DNS response policy for Private Google Access that applies to the routing VPC network and all workload VPC networks.
  4. In the DNS response policy create a rule with DNS name `*.googleapis.com.` and the following local data:

```text
name="*.googleapis.com.",type="A",ttl=3600,rrdatas="199.36.153.4|199.36.153.5|199.36.153.6|199.36.153.7"
```

#### Reliability

- "To get 99.99% availability for Cloud Interconnect, you must connect to two different Google Cloud regions even if you have VMs in only one region."
- To limit exposure to regional failures, duplicate the deployment in multiple regions using the multi-regional deployment archetype.
- Create enough VPN tunnels for the expected traffic between the services-access VPC and other networks; individual tunnels have bandwidth limits. The same applies to HA VPN between external networks and the routing VPC.

#### Performance optimization

- You might improve performance by increasing the maximum transmission unit (MTU) of networks and connections.
- Communication between the routing VPC and workload resources over VPC Network Peering provides full-line-rate throughput for all VMs in the network at no additional cost; consider VPC Network Peering quotas and limits when planning.
- Connect the external network to the routing VPC with HA VPN or Cloud Interconnect; see "Choosing a Network Connectivity product" for cost versus performance.

## Options / Props

### Components

| Component | Purpose | Interactions |
|---|---|---|
| External networks (on-premises or other CSP network) | Hosts the clients of workloads that run in the workload VPCs and in the services-access VPCs. External networks can also host services. | Exchanges data with Google Cloud's VPC networks through the NVAs that are hosted in the routing VPC network. Connects to the routing VPC network by using Cloud Interconnect or HA VPN. Terminates one end of the following flows: - External-to-services-access - External-to-workload |
| Routing VPC network (also known as the transit VPC network) | Acts as a hub for the external network, services-access VPC network, and workload VPC networks. Hosts the NVAs that are used to process inter-network traffic. | Connects the external network, the services-access VPC network, and the workload VPC networks together through a combination of Cloud Interconnect, HA VPN, and VPC Network Peering. When traffic from the external, services-access, and workload networks passes through the routing network, policy-based routes send the traffic to the NVAs. |
| Services-access VPC network | Provides access points to managed services that are hosted in other networks. The services-access network can also host services directly if needed. | Exchanges data with the external and workload networks through the routing network. Connects to the routing VPC by using HA VPN. Transitive routing, which is provided by HA VPN, allows external traffic to reach managed services VPCs through the services-access VPC network. If the services-access VPC network hosts services directly, terminates one end of flows from all other networks. |
| Managed services VPC network | Hosts managed services that are needed by clients in other networks. | Exchanges data with the external, services-access, and workload networks. Connects to the services-access VPC network by using private services access, which uses VPC Network Peering, or by using Private Service Connect. Terminates one end of flows from all other networks. |
| Workload VPC networks | Hosts workloads that are needed by clients in other networks. | Exchanges data with the external and services-access VPC networks through the routing VPC network. Connects to the routing network by using VPC Network Peering. Connects to other workload VPC networks by using NCC. Terminates one end of the following flows: - External-to-workload - Workload-to-services-access - Workload-to-workload |
| Internet access VPC network | Provides access to the internet for workloads that need it. | Provides outbound access to internet for workloads that need to download updates or other data from the internet. Data travels through the NVAs and out through Cloud NAT. Terminates one end of the following flows: - Workload-to-internet - Services-access-to-internet |

### Traffic flows

| Source | Destination | Description |
|---|---|---|
| External network | Services-access VPC network | 1. Traffic follows routes over the Cloud Interconnect connections to the routing VPC network. The routes are announced by the external-facing Cloud Router. 2. In the routing VPC network, traffic follows an untagged policy-based route to the internal passthrough Network Load Balancer in front of the NVAs. 3. A skip policy-based route is assigned to the NVA VMs. The route causes traffic leaving an NVA to skip the untagged policy-based route and instead follow VPC routing. 4. Traffic follows a custom route to the services-access VPC network. The route is announced across the HA VPN connection. Traffic that's destined for an attached managed services VPC network follows VPC Network Peering custom routes to the managed services network. |
| Services-access VPC network | External network | 1. Traffic follows a custom route across the HA VPN tunnels to the routing VPC network. 2. In the routing VPC network, traffic follows an untagged policy-based route to the internal passthrough Network Load Balancer that's in front of the NVAs. 3. A policy-based skip route assigned to the NVA VMs causes traffic leaving an NVA to skip the untagged policy-based route and instead follow VPC routing. 4. Traffic follows routes across the external connections back to the external network. The routes were learned from the external routers over BGP. |
| External network | Workload VPC network | 1. Traffic follows routes over the external connections to the routing network. The routes were announced by the external-facing Cloud Router. 2. In the routing VPC network, traffic follows an untagged policy-based route to the internal passthrough Network Load Balancer in front of the NVAs. 3. A policy-based skip route assigned to the NVA VMs causes traffic leaving an NVA to skip the untagged policy-based route and instead follow VPC routing. 4. Traffic follows the subnet route to the relevant workload VPC network. The route was learned through VPC Network Peering. |
| Workload VPC network | External network | 1. Traffic follows a policy-based route that's programmed in the workload VPC to the internal passthrough Network Load Balancer in front of the NVAs in the routing VPC network. 2. A policy-based skip route assigned to the NVA VMs causes traffic leaving an NVA to skip the untagged policy-based route and instead follow VPC routing. 3. Traffic follows dynamic routes across the external connections back to the external network. The routes are learned from the external routers using BGP. |
| Workload VPC network | Services-access VPC network | 1. Traffic follows a policy-based route that's programmed in the workload VPC to the internal passthrough Network Load Balancer in front of the NVAs in the routing VPC network. 2. A policy-based skip route assigned to the NVA VMs causes traffic leaving an NVA to skip the untagged policy-based route and instead follow VPC routing. 3. Traffic follows a dynamic route through one of the HA VPN tunnels to the services-access VPC network. The route was learned from BGP custom route announcements. |
| Services-access VPC network | Workload VPC network | 1. Traffic follows a custom route to the routing VPC network. The route was announced across the HA VPN tunnels. 2. In the routing VPC network, traffic follows an untagged policy-based route to the internal passthrough Network Load Balancer in front of the NVAs. 3. A policy-based skip route assigned to the NVA VMs causes traffic leaving an NVA to skip the untagged policy-based route and instead follow VPC routing. 4. Traffic follows the subnet route to the relevant workload VPC network. The route was learned through VPC Network Peering. |
| Workload VPC network | Workload VPC network | Traffic that leaves one workload VPC network follows the more specific route to the other workload VPC network through NCC. Return traffic reverses this path. This traffic doesn't pass through the NVAs. |

### Products used

| Product | Description in the source |
|---|---|
| Virtual Private Cloud (VPC) | A virtual system that provides global, scalable networking functionality for your Google Cloud workloads. VPC includes VPC Network Peering, Private Service Connect, private services access, and Shared VPC. |
| Network Connectivity Center | An orchestration framework that simplifies network connectivity among spoke resources that are connected to a central management resource called a hub. |
| Cloud Interconnect | A service that extends your external network to the Google network through a high-availability, low-latency connection. |
| Cloud VPN | A service that securely extends your peer network to Google's network through an IPsec VPN tunnel. |
| Cloud Router | A distributed and fully managed offering that provides Border Gateway Protocol (BGP) speaker and responder capabilities. Cloud Router works with Cloud Interconnect, Cloud VPN, and Router appliances to create dynamic routes in VPC networks based on BGP-received and custom learned routes. |
| Compute Engine | A secure and customizable compute service that lets you create and run VMs on Google's infrastructure. |
| Cloud Load Balancing | A portfolio of high performance, scalable, global and regional load balancers. |
| Cloud Next Generation Firewall | A fully distributed firewall service with advanced protection capabilities, micro-segmentation, and simplified management to help protect your Google Cloud workloads from internal and external attacks. |

## Notes

- The Products used table lists the source's bulleted product list; the Components and Traffic flows tables are the source's tables.
- Source: https://docs.cloud.google.com/architecture/ccn-distributed-apps-design/ccn-nva-ra (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Product setup of VPC, Cloud Interconnect, Cloud VPN, Cloud Router, Cloud NGFW and Cloud NAT belongs to the `gcp-networking` skill; the NVA load balancer to `gcp-load-balancing`; NVA instance groups to `gcp-compute`.

## Related

- [ccn-nva-ra-deployment.md](./ccn-nva-ra-deployment.md)
- [security.md](./security.md)
- [connectivity-internal-dns.md](./connectivity-internal-dns.md)
