---
source: https://docs.cloud.google.com/architecture/patterns-for-connecting-other-csps-with-gcp
---

# Patterns for connecting other cloud service providers with Google Cloud

Helps decide how to connect Google Cloud with other cloud service providers (CSP) such as AWS and Microsoft Azure for data transfers between virtual networks. This page covers the overview, initial considerations, the internet and managed VPN options, and the comparison of all five options; the three interconnect options are in [patterns-for-connecting-other-csps-with-gcp-interconnect.md](./patterns-for-connecting-other-csps-with-gcp-interconnect.md).

## Signature / Usage

### Scope and options

- Many organizations operate on multiple cloud platforms, temporarily during a migration or as a long-term multicloud strategy. The five options differ in transfer speed, latency, reliability, SLAs, complexity and costs:
  - Transfer of data through public IP addresses over the internet.
  - A managed VPN service between Google Cloud and the other CSP.
  - Partner Interconnect to a partner that can directly connect with the other CSP.
  - Dedicated Interconnect to transfer data to the other CSP through a common point of presence (PoP).
  - Cross-Cloud Interconnect for a managed connection to another CSP.
- The document covers data transfers between virtual machines in Google Cloud and the other CSP's virtual networks. It applies when transferring large amounts of data for a short period (for example a data migration project) and for continuous transfers between providers (for example compute on another CSP and big data on Google Cloud).

### Initial considerations

- Choose cloud regions: if resources of both providers are in regions geographically close to each other, there is a cost and latency advantage. Data flows from the Google Cloud region to Google's edge PoP, through a third-party facility between Google Cloud and the other CSP, then from the other CSP's edge PoP to the region of its resources (reverse for the opposite direction). The end-to-end path determines latency; for some solutions network costs also increase when the edge PoPs of both providers aren't in one metropolitan area. Choose suitable regions in each cloud (see Best practices for Compute Engine region selection).
- Transfer of data in Cloud Storage and BigQuery: only data inside a Google Cloud VPC environment passes a Cloud VPN tunnel or Cloud Interconnect connection by default. To transfer data to and from other Google services use Private Service Connect and Private Google Access for on-premises hosts from the other CSP's environment. For another CSP's object storage, database or data warehouse, check whether data can pass through their interconnect or managed VPN product; otherwise proxy virtual machines in that CSP's environment may pass it through the connection you want. For Cloud Storage or BigQuery you can also use Storage Transfer Service or BigQuery Data Transfer Service.

### Transfer through external IP addresses over the internet

- The easiest way: use the internet with external IP addresses. Between the network edges, data passes through the internet or a direct peering between Google Cloud and the other CSP; it can only pass between resources that have public IP addresses.
- How Google connects to other networks: Google's primary ASN is 15169. A network can buy internet service from an ISP with connectivity to Google (IP transit) or connect directly to Google (peering; at scale generally preferred over transit for control over performance and cost). AS15169 has an open peering policy (the network must meet the technical requirements); Google is directly peered with almost all major ISPs and cloud service providers in multiple locations.
- Implementation: all VMs that transfer data must have a public IP address; open the firewall to allow a connection from the other provider's public IP address on one end. No extra steps are needed.
- Transfer speed and latency: no guaranteed speed and latency; capacity is shared with other customers and services, but latency is often similar or lower than other options. Test latency and bandwidth between your chosen regions (for example with iperf or netperf, or a custom benchmark); "If you require a dedicated bandwidth between both environments, you should choose another solution." Per-tunnel IPsec VPN capacity can vary from vendor to vendor.
- Security: "Traffic over the internet isn't encrypted" and might pass through third-party ISPs, autonomous systems and facilities; encrypt sensitive traffic at the application layer or choose another solution.
- Reliability and SLA: multiple diverse internet paths and direct peering at multiple locations, but "Google Cloud doesn't provide any SLAs for connectivity to other CSPs over the internet". Providers' routing policies differ (for example many AWS regions announce only local routes because AWS VPCs are regional only while Google Cloud VPCs are global), so customers may rely on links at a single peering location; architect for multi-region deployments to tolerate regional failures (additional gateways and tunnels, virtual network peering, other multi-region topologies in the third-party cloud). Build applications to "fail open" (still function, or return helpful error messages, if connectivity to a third-party service fails). When issues with internet routing occur, the Google network team will attempt to restore connectivity with the third party, but not all issues are under Google's control and repair might depend on a third party (ISP or cloud provider). Customers have the most influence over how operators respond to outages, so have support coverage with all providers, a plan to escalate issues, and periodic BCP (business continuity process) drills to ensure the resilience of applications architected on multicloud.
- Pricing: normal internet egress rates apply for traffic leaving Google Cloud; where latency isn't critical the Standard Network Service Tier is a lower pricing tier. Other CSPs charge on their own terms (often only egress); see their price lists.

### Managed VPN between cloud providers

- Managed VPN services from both providers give an encrypted channel between virtual networks and let you transfer data using private IP addresses; it extends the internet option without requiring hardware or partners. Data still uses the internet.
- Implementation: HA VPN is Google's managed VPN service for encrypted IPsec tunnels; other CSPs offer their own (for example AWS Site-to-Site VPN, Azure VPN gateway). HA VPN can be used by itself or set up as a Network Connectivity Center hybrid spoke. HA VPN has no built-in NAT, but you can enable Hybrid NAT on the connection.
- With Cloud Router in global dynamic routing mode you can reach all regions in a global VPC network using VPN tunnels to one region; for other CSPs you might need VPN tunnels per region. Multiple virtual networks that aren't peered must each be connected independently by VPN. Google Cloud offers interoperability guides with step-by-step instructions for VPN tunnels to other major cloud providers.
- Transfer speed and latency: roughly the same internet paths, with a small overhead. Bandwidth is limited by the maximum bandwidth per VPN tunnel on Google Cloud, the other CSP's tunnel maximum and the internet path; for higher bandwidth deploy additional tunnels (see HA VPN topologies to increase bandwidth). No guarantees on latency or bandwidth.
- Security: IPsec tunnels are encrypted with ciphers accepted by both CSPs (see Cloud VPN supported IKE ciphers and the AWS and Azure references).
- Reliability and SLA: Cloud VPN offers an SLA; other CSPs sometimes do for their VPN products, but these only cover the VPN gateways' availability and not connectivity to other CSPs over the internet, so "there is no SLA on the end-to-end solution". To increase reliability, consider additional VPN gateways and tunnels on both sides.
- Pricing: hourly charge for the managed VPN service on Google Cloud and other CSPs, plus data transferred through the gateways (standard internet data transfer charges). "In many cases, data transfer charges exceed the fixed cost for this solution."

## Options / Props

### Recommended choices (comparison of options)

| Situation | Option |
|-----------|--------|
| Data exchanged occasionally or at low volume and transfers aren't critical | Transfer over the internet: simplest option, still relatively low latency and high bandwidth |
| Encryption or transfer of smaller amounts of data using private IP addresses is required | Cloud VPN and a managed VPN service on the other CSP's side |
| Transfer larger amounts of data | Partner Interconnect with a multicloud enabled partner: dedicated capacity, lower cost for data transfers, and depending on topology an SLA for each part of the solution; capacity is normally less than 10 Gbps per connection |
| Connecting on-premises equipment to multiple clouds | Dedicated Interconnect through a common PoP: additional complexity of managing your own hardware and colocation relationships; unless infrastructure is already in place, reserved for typical data transfer rates of 10 Gbps or more |
| No wish to manage cross-connects and routing equipment in remote PoPs | Cross-Cloud Interconnect: a managed solution where Google handles that for you |

## Notes

- The source includes a decision flow chart image; its content is not stated in text and is not reproduced. The options differ in speed, availability, complexity, security and pricing, and "You should evaluate all options thoroughly according to your needs."
- Cloud VPN, Interconnect, Cloud Router, Hybrid NAT and NCC product setup belongs to `gcp-networking`. Product-pair guidance for AWS to Google Cloud migrations (EC2 and EKS only) will be covered by `gcp-hybrid-migration` (planned); the Azure product-pair guides are hosted outside Architecture Center (https://googlecloudplatform.github.io/cloud-solutions/migrate-from-azure-to-google-cloud/) and are not collected.
- Source inconsistency: the source says, under Reliability and SLA, that Cloud VPN offers an SLA; the Cloud VPN documentation (https://docs.cloud.google.com/network-connectivity/docs/vpn/concepts/overview and https://docs.cloud.google.com/network-connectivity/docs/vpn/concepts/topologies, retrieved 2026-11-30) states that the SLA depends on the topology (HA VPN is 99.99% for most topologies with a few exceptions, Classic VPN is 99.9%), that an HA VPN gateway with only one active interface and one external IP address gets no availability SLA, and that the 99.99% SLA requires at least one tunnel on each HA VPN gateway interface. Configure tunnels on both interfaces and check the topology before quoting an SLA. Cloud VPN is covered by gcp-networking.
- Source: https://docs.cloud.google.com/architecture/patterns-for-connecting-other-csps-with-gcp (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [patterns-for-connecting-other-csps-with-gcp-interconnect.md](./patterns-for-connecting-other-csps-with-gcp-interconnect.md)
- [design-considerations.md](./design-considerations.md)
