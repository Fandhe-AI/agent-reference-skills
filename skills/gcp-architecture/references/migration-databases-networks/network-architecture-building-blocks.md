---
source: https://docs.cloud.google.com/architecture/network-architecture
---

# Designing networks for migrating enterprise workloads: Building blocks for cloud networking

The Google Cloud products used as building blocks for network connectivity, network security, service networking, service security, content delivery and observability, as described in the network architecture guide. You can use one or more products in a given block.

## Signature / Usage

### Network connectivity

Base of the hierarchy: connects Google Cloud resources to on-premises data centers or other clouds. Depending on needs you might use one product or all.

- Cloud VPN: IPsec VPN connections between remote branch offices or other cloud providers and VPC networks; traffic is encrypted by one VPN gateway and decrypted by the other. Lower cost but lower bandwidth than Cloud Interconnect. HA VPN can meet an SLA requirement of up to 99.99% availability with a conforming architecture. A good choice for non-mission-critical use cases or extending connectivity to other cloud providers.
- Cloud Interconnect: enterprise-grade dedicated connectivity with higher throughput and more reliable performance than VPN or internet ingress. Dedicated Interconnect: direct physical connectivity from your routers; requires connecting at a colocation facility where Google has a presence. Partner Interconnect: through partners (broader reach or other bandwidth options); does not require a colocation facility. Cross-Cloud Interconnect: dedicated direct connectivity from VPC networks to other cloud providers. Traffic doesn't traverse the public internet; up to 99.99% availability with the appropriate architecture; consider it for workloads needing low latency, high bandwidth and predictable performance with all traffic private.
- Network Connectivity Center (NCC) for hybrid: site-to-site connectivity among on-premises and other cloud networks over Google's backbone. Extend an SD-WAN overlay to Google Cloud by configuring a VM or third-party router appliance as a logical spoke attachment; access VPC resources via Router appliance, VPN or Cloud Interconnect spokes; consolidate connectivity with a single view.
- NCC for VPC networks: mesh or star topology among many VPC networks using VPC spokes; connect the hub to on-premises or other clouds with hybrid spokes.
- VPC Network Peering: connects VPC networks so workloads communicate internally regardless of project or organization; traffic stays within Google's network. "VPC Network Peering requires that the networks to be peered don't have overlapping IP addresses."

### Network security

Allows or denies access based on characteristics of IP packets.

- Cloud NGFW: a distributed firewall service applying firewall policies at organization, folder and network level. Enabled rules are always enforced regardless of instance configuration, operating system or whether VMs have fully booted; applied per instance (VM-to-VM and external connections); IAM-governed Tags control which VMs rules cover; offers the option to do L7 inspection of packets.
- Packet mirroring: clones traffic of specific instances and forwards it to collectors; captures all traffic and packet data including payloads and headers; ingress, egress or both; mirroring happens on the VM instances, not on the network.
- Network virtual appliance: VM images from Google Cloud Marketplace on VMs with multiple network interfaces, each attached to a different VPC network, to apply controls consistent with on-premises. Use cases: next-generation firewall (when Cloud NGFW doesn't cover the situation or for management consistency with on-premises); IDS/IPS ("To prevent intrusions, IPS devices can block malicious traffic from reaching its destination. Google Cloud offers Cloud Intrusion Detection System (Cloud IDS) as a managed service."); secure web gateway (managed: Secure Web Proxy); NAT gateway (managed: Cloud NAT); web application firewall (Google Cloud Armor security policies; "The exact functionality differs between WAF vendors, so it's important to determine what you need").
- Cloud IDS: threat detection for intrusions, malware, spyware and command-and-control attacks; creates a Google-managed peered network with VMs receiving mirrored traffic inspected by Palo Alto Networks threat protection technologies; full visibility into intra-subnet traffic (VM-to-VM, lateral movement).
- Cloud NAT: fully managed, software-defined NAT; source NAT for internet-facing traffic from VMs without external IP addresses.
- Firewall Insights: shows how firewall rules are used, exposes misconfigurations, identifies rules that could be stricter, and uses machine learning to predict future usage to decide whether to remove or tighten overly permissive rules.
- Network logging: Firewall Rules Logging (audit, verify and analyze rule effects, enabled per rule regardless of action or direction) and VPC Flow Logs (a sample of flows sent and received by VM instances including GKE nodes; for monitoring, forensics, real-time security analysis and expense optimization).

### Service networking

Lookup services (DNS, Service Directory) and getting requests to the correct place (Private Service Connect, Cloud Load Balancing).

- Cloud DNS: reliable, low-latency name resolution; public zones (visible to the internet) and private managed zones (visible only from specified VPC networks).
- Cloud Load Balancing: the "front door" for routing and scaling traffic across clouds or hybrid environments; global and regional, external and internal, Layer 4 and Layer 7.
- Service Directory: single secure place to publish, discover and connect services with identity-based access control; register named services and endpoints manually or via integrations with Private Service Connect, GKE and Cloud Load Balancing; discovery via HTTP and gRPC APIs and Cloud DNS.
- Cloud Service Mesh: traffic management and security policies for distributed apps; Kubernetes-based regional and global deployments (Google Cloud and on-premises) with a managed Istio product; also Google Cloud using proxies on VMs or proxyless gRPC.
- Private Service Connect: service abstractions that make workloads accessible across VPC networks through a single endpoint in a client-server model, exposing only the service rather than the network. A consumer VPC uses a private IP to reach a Google API or a service in another VPC; extendable to on-premises. Layer 4: the producer creates Private Service Connect (NAT) subnets; source NAT lets consumers and producers use overlapping IP addresses. Layer 7: a Private Service Connect backend using an internal Application Load Balancer, choosing services with a URL map.
- Private services access: a private connection between your VPC and a network owned by Google or a third party (service producers), using VPC Network Peering, requiring the producer and consumer VPC networks to be peered. Different from Private Service Connect, which projects a single private IP into your subnet. VM instances need no internet access or external IPs; extendable to on-premises with Cloud VPN or Cloud Interconnect.
- Serverless VPC Access: connect directly to your VPC network from Cloud Run, App Engine or Cloud Run functions using internal DNS and IPs; internal traffic goes from the VPC to the serverless environment only as a response to a request sent through the connector. Benefits: requests never exposed to the internet; potentially lower latency than over the internet.
- Direct VPC egress: lets a Cloud Run service send traffic to a VPC network without a Serverless VPC Access connector.

### Service security

Controls access by requestor identity or higher-level packet patterns.

- Cloud Armor: WAF and DDoS mitigation against DDoS, web-based attacks (XSS, SQLi), and fraud and automation-based attacks; inspects requests at Google's global edge; built-in WAF rules, an ML-based attack detection system (Adaptive Protection), and reCAPTCHA integration.
- Identity-Aware Proxy (IAP): context-aware access controls for cloud-based applications and VMs on Google Cloud or connected via hybrid networking; verifies user identity and whether the request originates from trusted sources; supports TCP tunneling for SSH/RDP.
- VPC Service Controls: mitigates data exfiltration risk from services such as Cloud Storage and BigQuery; perimeters limit access by cloud-native identity constructs like service accounts and VPC networks; "After a perimeter has been created, access to the specified Google services is denied unless the request comes from within the perimeter."

### Content delivery and observability

- Cloud CDN: static content acceleration via Google's global edge network.
- Media CDN: Google's media delivery solution for high-throughput egress workloads.
- Network Intelligence Center: several products addressing network observability, with insights on network health and issues.

## Options / Props

| Block | Products named |
|---|---|
| Network connectivity | Cloud VPN (HA VPN); Cloud Interconnect (Dedicated, Partner, Cross-Cloud); Network Connectivity Center; VPC Network Peering |
| Network security | Cloud NGFW; packet mirroring; network virtual appliances; Cloud IDS; Cloud NAT; Firewall Insights; Firewall Rules Logging; VPC Flow Logs |
| Service networking | Cloud DNS; Cloud Load Balancing; Service Directory; Cloud Service Mesh; Private Service Connect; private services access; Serverless VPC Access; Direct VPC egress |
| Service security | Cloud Armor; IAP; VPC Service Controls |
| Content delivery | Cloud CDN; Media CDN |
| Observability | Network Intelligence Center |

| Connectivity option | Notes |
|---|---|
| Cloud VPN | Lower cost, lower bandwidth; HA VPN up to 99.99% availability |
| Dedicated Interconnect | Direct physical connectivity; needs colocation facility |
| Partner Interconnect | Via partners; no colocation facility needed |
| Cross-Cloud Interconnect | Dedicated connectivity to other cloud providers |
| VPC Network Peering | No overlapping IP addresses allowed |

## Notes

- Cloud IDS and IPS: the source lists Cloud IDS as the managed service for the "Intrusion detection system/intrusion prevention system (IDS/IPS)" appliance use case; the Cloud IDS documentation (https://docs.cloud.google.com/intrusion-detection-system/docs/overview, retrieved 2026-11-30) states that "Cloud IDS detects and alerts on threats, but it does not take action to prevent attacks or repair damage. To take action on the threats that Cloud IDS detects, you can use products such as Cloud Next Generation Firewall." Cloud IDS replaces only the detection part of an IDS/IPS appliance; if you need to block intrusions, keep an IPS appliance or use a prevention product such as Cloud NGFW. Cloud IDS and Cloud NGFW are covered by gcp-networking.
- Source inconsistency: the source says "After a perimeter has been created, access to the specified Google services is denied unless the request comes from within the perimeter"; the VPC Service Controls documentation (https://docs.cloud.google.com/vpc-service-controls/docs/overview, retrieved 2026-11-30) states that ingress rules and access levels (based on source IP address, identity, or source Google Cloud project) can allow requests from outside the perimeter, and that egress rules allow resources inside it to reach resources outside. Do not assume a perimeter blocks every outside request or every inside-to-outside call; define the ingress and egress rules and access levels explicitly. VPC Service Controls is covered by gcp-security.
- Source inconsistency: the source says Cloud NGFW "offers the option to do L7 inspection of packets"; the Cloud NGFW documentation (https://docs.cloud.google.com/firewall/docs/about-firewalls, retrieved 2026-11-30) states that Layer 7 security (URL filtering, Advanced malware sandbox, intrusion detection and prevention) belongs to the Cloud NGFW Enterprise tier. Do not assume Layer 7 inspection is available with the other Cloud NGFW tiers; choose the Enterprise tier if you need it. Cloud NGFW is covered by gcp-networking.
- Source inconsistency: the source says Cloud Armor has "an advanced ML-based attack detection system that builds a model of good traffic and then detects bad traffic"; the Cloud Armor documentation (https://docs.cloud.google.com/armor/docs/cloud-armor-overview, retrieved 2026-11-30) states that Adaptive Protection requires an active Cloud Armor Enterprise subscription and is enabled per security policy. Do not assume Adaptive Protection is available on every Cloud Armor configuration; confirm the Cloud Armor Enterprise subscription first. Cloud Armor is covered by gcp-security.
- The tables in Options / Props summarize the source's prose; the source has no such tables.
- Product setup belongs to `gcp-networking`, `gcp-load-balancing` (Cloud Load Balancing, Cloud CDN, Media CDN, Cloud Armor guides), `gcp-security` (Cloud Armor, IAP, VPC Service Controls), `gcp-run` (Serverless VPC Access, Direct VPC egress) and `gcp-observability`; Cloud Service Mesh to `gcp-gke`.
- Source: https://docs.cloud.google.com/architecture/network-architecture (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [network-architecture.md](./network-architecture.md)
- [network-secure-intra-cloud-access.md](./network-secure-intra-cloud-access.md)
