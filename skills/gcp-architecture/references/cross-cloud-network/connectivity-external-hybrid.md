---
source: https://docs.cloud.google.com/architecture/ccn-distributed-apps-design/connectivity
---

# Cross-Cloud Network connectivity: external and hybrid connectivity

Second part of the Cross-Cloud Network connectivity guide: private connections to other cloud providers and to on-premises data centers, inter-domain routing, encryption of inter-domain traffic, and internet connectivity for workloads.

## Signature / Usage

### Transit VPC as shared connectivity service

- External networks can be owned and managed by different organizations and connect physically at one or more network-to-network interfaces (NNIs). The combination of NNIs "must be designed, provisioned, and configured for performance, resiliency, privacy, and security".
- For modularity, reusability and the ability to insert security NVAs, place external connections and routing in a transit VPC, which then serves as a shared connectivity service for other VPCs. Routing policies for resiliency, failover and path preference across domains are configured once in the transit VPC and reused by many VPC networks.
- Other VPCs connect to the transit VPC using VPC Network Peering, Network Connectivity Center, or HA VPN. Multiple transit VPCs can be used for connectivity in different regions.

### Private connections to other cloud providers

- Services in other cloud service provider (CSP) networks can be reached over the internet or private connections; "We recommend private connections". Consider throughput, privacy, cost and operational viability.
- To maximize throughput while enhancing privacy, use a direct high-speed connection between cloud networks. "We recommend" Cross-Cloud Interconnect: direct connections, MACsec encryption, and a throughput rate of up to 100 Gbps per link.
- If you can't use Cross-Cloud Interconnect, use Dedicated Interconnect or Partner Interconnect through a colocation facility.
- Select connection locations by proximity to the target regions:
  - For Cross-Cloud Interconnect, check the list of locations available for both Google Cloud and CSPs (availability varies by cloud provider).
  - For Dedicated Interconnect or Partner Interconnect, choose a low-latency location for the colocation facility.
  - Evaluate latency between the given point of presence (POP) edge and the relevant region in each CSP.
- For reliability, "we recommend a configuration that supports a 99.99% uptime SLA for production workloads" (see Cross-Cloud Interconnect high availability, and "Establish 99.99% availability" for Dedicated Interconnect and Partner Interconnect).
- If you don't need high bandwidth between CSPs, VPN tunnels can be used to get started and upgraded to Cross-Cloud Interconnect when applications use more bandwidth. VPN tunnels can also achieve a 99.99% SLA (see HA VPN topologies).

### Private connections to on-premises data centers

- Options: Dedicated Interconnect, Partner Interconnect, HA VPN.
- Routing considerations are similar to those for private connections to other cloud providers. On-premises routers connect to Cloud Router through a peering policy.

### Inter-domain routing with external networks

- Use multiple paths to connect the networks to increase resiliency and throughput.
- Traffic crossing network domains must be inspected by stateful security devices, so flow symmetry at the boundary between domains is required.
- For networks that transfer data across multiple regions, cost and service quality may differ significantly; you might prefer some networks over others.
- Set the inter-domain routing policy to meet requirements for inter-regional transit, traffic symmetry, throughput and resiliency. It depends on functions available at each domain edge and on how neighboring domains are structured (autonomous system and IP addressing). To improve scalability without exceeding prefix limits on edge devices, "we recommend that your IP addressing plan results in fewer aggregate prefixes for each region and domain combination".
- Inter-regional routing considerations:
  - Google Cloud VPC networks and Cloud Router both support global cross-region routing; other CSPs might have regional VPCs and BGP scopes.
  - Cloud Router automatically advertises routes with predetermined path preferences based on regional proximity, depending on the configured dynamic routing mode of the VPC; you might need to override these preferences.
  - CSPs support different BGP and BFD functions, and Cloud Router has specific route policy capabilities (see Establish BGP sessions).
  - CSPs might use different BGP tie-breaking attributes for route preference.

#### Single region inter-domain routing

- Start with single region inter-domain routing and build on it for multiple regions.
- Cloud Interconnect designs "are required to have a minimum of two connection locations that are in the same region but different edge availability domains".
- Decide between active/active and active/passive duplicate connections:
  - Active/active uses ECMP routing to aggregate the bandwidth of both paths and use them simultaneously. Cloud Interconnect also supports LACP-aggregated links for up to 200 Gbps aggregate bandwidth per path.
  - Active/passive forces one link to be a ready standby that only takes traffic if the active link is interrupted.
- "We recommend an active/active design for intra-regional links." Certain on-premises topologies combined with stateful security functions can necessitate active/passive.
- Cloud Router is instantiated across multiple zones for higher resiliency. All resilient connections converge at a single Cloud Router within a region. This design can support a 99.9% availability SLA within a single metropolitan area when following "Establish 99.9% availability for Dedicated Interconnect".

#### Multi-region inter-domain routing

- Peering the networks at multiple geographical areas provides backup connectivity and can raise the availability SLA to 99.99% (on-premises routers in two locations connected redundantly to Cloud Routers in two different regions).
- Beyond resiliency, the multi-regional routing design should achieve flow symmetry and indicate the preferred network for inter-regional communications, using hot-potato and cold-potato routing. Pair cold-potato routing in one domain with hot-potato routing in the peer domain. For the cold-potato domain, "we recommend using the Google Cloud network domain", which provides global VPC routing functionality.
- Flow symmetry is not always mandatory, but flow asymmetry can cause issues with stateful security functions.
- Cold-potato: traffic stays on the originating network until it reaches the region closest to the destination. Hot-potato: traffic switches to the other network in the originating region and travels across that network to the destination.

### Encryption of inter-domain traffic

"Unless otherwise noted, traffic is not encrypted on Cloud Interconnect connections between different CSPs or between Google Cloud and on-premise data centers." If encryption is required:

- **MACsec for Cloud Interconnect**: encrypts traffic over Cloud Interconnect connections between your routers and Google's edge routers.
- **HA VPN over Cloud Interconnect**: uses multiple HA VPN tunnels to provide the full bandwidth of the underlying Cloud Interconnect connections. The tunnels are IPsec encrypted and deployed over Cloud Interconnect connections that may also be MACsec encrypted; the Cloud Interconnect connections are configured to allow only HA VPN traffic.

### Internet connectivity for workloads

- For both inbound and outbound internet connectivity, reply traffic is assumed to follow statefully the reverse direction of the original request. Inbound and outbound features are generally separate, except external IP addresses, which provide both directions.

#### Inbound

- Inbound connectivity provides public endpoints for cloud-hosted services (for example web application servers and game servers). The main feature is Cloud Load Balancing; VPC network design is independent of its ability to provide inbound internet connectivity.
- Paths: routing paths for external passthrough Network Load Balancers (clients to backend VMs); routing paths between Google Front Ends (GFEs) and backends (global external Application Load Balancers and global external proxy Network Load Balancers); a proxy-only subnet (Envoy proxies for regional external Application Load Balancers or regional external proxy Network Load Balancers).

#### Outbound

- Examples: accessing third-party APIs, downloading software packages and updates, sending push notifications to internet webhooks.
- Use Google Cloud built-in options (see "Alternatives to using an external IP address") or central NGFW NVAs (see the security page).
- The main path is the default internet gateway destination in the VPC routing table, often the default route. Both external IPs and Cloud NAT require a route pointing at the VPC's default internet gateway, so "VPC routing designs that override the default route must provide outbound connectivity through other means".
- To secure outbound connectivity, Google Cloud offers Cloud Next Generation Firewall enforcement and Secure Web Proxy (deeper filtering on HTTP and HTTPS URLs). In all cases traffic follows the default route to the default internet gateway or a custom default route in the VPC routing table.

#### Using your own IPs

- You can use Google-owned IPv4 addresses or Bring your own IP addresses (BYOIP) to use an IPv4 space your organization owns. Most Google Cloud products that need an internet-routable IP address support BYOIP ranges.
- BYOIP lets you control the reputation of the IP space through exclusive use, helps with portability of connectivity, and can save IP address costs.

## Options / Props

### Connectivity options by destination

| Destination | Options named in the source | Notes |
|---|---|---|
| Other CSP (preferred) | Cross-Cloud Interconnect | Direct connection; MACsec; up to 100 Gbps per link |
| Other CSP (fallback) | Dedicated Interconnect or Partner Interconnect via a colocation facility | Choose a low-latency location |
| Other CSP (low bandwidth) | HA VPN tunnels | Can reach a 99.99% SLA; upgrade to Cross-Cloud Interconnect as bandwidth grows |
| On-premises data center | Dedicated Interconnect, Partner Interconnect, HA VPN | Routing considerations similar to CSP connections |

### Availability targets

| Topology | Availability SLA |
|---|---|
| Two Cloud Interconnect locations in one region (different edge availability domains), single Cloud Router, single metropolitan area | 99.9% |
| Redundant connections to Cloud Routers in two different regions | 99.99% |
| Production workloads cross-cloud | Recommended configuration supports 99.99% |

### Active/active vs active/passive

| Design | Behavior | When |
|---|---|---|
| Active/active | ECMP aggregates both paths; LACP-aggregated links up to 200 Gbps per path | Recommended for intra-regional links |
| Active/passive | One link is a standby and takes traffic only if the active link fails | Needed by certain on-premises topologies with stateful security functions |

### Encryption options

| Option | Scope |
|---|---|
| MACsec for Cloud Interconnect | Between your routers and Google's edge routers |
| HA VPN over Cloud Interconnect | IPsec tunnels over Interconnect connections that allow only HA VPN traffic; may also be MACsec encrypted |

## Notes

- The tables in Options / Props summarize the source's prose; the source has no such tables.
- Source: https://docs.cloud.google.com/architecture/ccn-distributed-apps-design/connectivity (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Product setup of Cloud Interconnect, Cloud VPN, Cloud Router, Cloud NAT and Secure Web Proxy belongs to the `gcp-networking` skill.

## Related

- [connectivity-project-structure.md](./connectivity-project-structure.md)
- [connectivity-internal-dns.md](./connectivity-internal-dns.md)
- [security.md](./security.md)
