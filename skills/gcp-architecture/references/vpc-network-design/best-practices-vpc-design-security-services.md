---
source: https://docs.cloud.google.com/architecture/best-practices-vpc-design
---

# VPC Design Best Practices: Network Security, NAT and DNS, API Access

Network security recommendations (limiting external access, service perimeters, firewall rules, tags and service accounts), Cloud NAT and Cloud DNS best practices, and API access for Google managed services. Part of the VPC best practices guide; see [best-practices-vpc-design-foundations.md](./best-practices-vpc-design-foundations.md) and [best-practices-vpc-design-connectivity.md](./best-practices-vpc-design-connectivity.md).

## Signature / Usage

### Network security

"Securing your Google Cloud resources is a shared responsibility. You must take appropriate measures to help ensure that your apps and data are protected."

#### Identify clear security objectives
- Before evaluating cloud-native or cloud-capable security controls, start with a set of clear security objectives all stakeholders agree to as a fundamental part of the product. They should emphasize achievability, documentation, and iteration so they can be referenced and improved throughout development.

#### Limit external access
- Resources in a VPC network get an internal IP address from the subnet's ranges and can communicate through internal IPs if firewall rules permit.
- Limit access to the internet to only resources that need it. Resources with only an internal IP address can still access many Google APIs and services through Private Service Connect or Private Google Access while remaining isolated from the public internet.
- Use organizational policies to further restrict which resources can use external IP addresses.
- To allow VMs to access the internet, use Secure Web Proxy if the traffic can be downloaded over HTTP(S) and you want to implement identity controls. Otherwise, use Cloud NAT.

#### Define service perimeters for sensitive data
- For workloads involving sensitive data, use VPC Service Controls to configure service perimeters around VPC resources and Google-managed services and control data movement across the perimeter boundary. You can group projects and your on-premises network into a single perimeter that prevents data access through Google-managed services.
- Service perimeters can't contain projects from different organizations, but perimeter bridges let projects and services in different perimeters communicate.

#### Manage traffic with Google Cloud firewall rules when possible
- VPC includes a stateful firewall that is horizontally scalable and applied to each VM in a distributed manner (Cloud NGFW).
- Google Cloud Marketplace offers third-party VMs for advanced security (protection from information leakage, application exploits, and privilege escalation), detecting known and unknown threats, and URL filtering; there are also operational benefits to a single vendor implementing policy across cloud providers and on-premises. Traffic is typically routed to these VMs through routes with the same priority (distributed by 5-tuple hash) or different priorities (redundant path). Most solutions require multi-NIC VMs.
- Scale considerations for third-party solutions: Limits (VM-based appliances must be inserted in the data path, requiring a multi-NIC VM bridging multiple VPC networks in the same project; VPC resource quotas are per project, so aggregate needs can become limiting); Performance (a single VM-based chokepoint goes against cloud design methodologies; mitigate by placing multiple NVAs in a managed instance group behind an internal passthrough Network Load Balancer).
- For high-scale architectures, "push security controls to your endpoints": harden VMs, use Google Cloud firewall rules, and optionally add host-based endpoint inspection agents that don't change the VPC forwarding architecture through multi-NIC VMs.

#### Use fewer, broader firewall rule sets when possible
- Only a certain number of rules can be programmed on any VM, but many rules can be combined into one complex rule. For example, if all VMs must allow 10 ingress TCP ports, one rule with all 10 ports is more efficient than 10 rules.
- Create a generic rule set for the entire VPC network, then more specific rule sets for smaller VM groupings using targets, starting broad and progressively narrowing: (1) rules common across all VMs in the VPC network; (2) rules grouped across several VMs such as a service instance group or subnet; (3) rules for individual VMs such as a NAT gateway or bastion host.

#### Isolate VMs using service accounts when possible
- Two common approaches for rules on a subset of VMs: subnet isolation and target filtering.
- Subnet isolation: the subnet is the security boundary across which firewall rules are applied; common on-premises where IP address and placement are part of VM identity. Identify VMs on a subnet by applying a unique Tag, network tag, or service account, and write rules that apply only to them. Example rule to permit all communication between VMs in the same subnet: Targets = Specified target tags; Target tags = `subnet-1`; Source filter = Subnets; Subnets = `subnet-1`.
- Target filtering: VMs reside on the same subnet or an arbitrary set of subnets; subnet membership is not part of instance identity. Use Tags, network tags, or service accounts to restrict access between VMs, with the same tag on each group sharing rules. Three-tier example (all instances in one subnet; tags `web`, `app`, `db`): users reach web, web reaches app, app reaches database, and no other communication is allowed (rules in the table below).
- "We recommend that you use Tags or service accounts where possible." Target (network) tags are not access-controlled and can be changed by someone with the `instanceAdmin` role while VMs are in service; Tags and service accounts are access-controlled (a user must be explicitly authorized to use a service account). There can only be one service account per instance but multiple tags, and a VM's service account can only be changed when the VM is stopped.

#### Use automation to monitor security policies when using tags
- An instance administrator can change network tags, which can circumvent security policy. If you use network tags in production, use an automation framework to overcome the lack of IAM governance over network tags.

#### Use additional tools to help secure and protect your apps
- Google Cloud global HTTP(S) load balancer for high availability and protocol normalization.
- Google Cloud Armor integrated with the HTTP(S) load balancer for DDoS protection and blocking or allowing IP addresses at the network edge.
- Identity-Aware Proxy (IAP) to verify user identity and request context to decide whether to grant access.
- Security Command Center as a single interface for security insights, anomaly detection, and vulnerability detection.

### Network services: NAT and DNS

#### Use fixed external IP addresses with Cloud NAT
- When you need fixed external IP addresses from a range of VMs (for example a third party allows requests only from specific external IPs), use Cloud NAT, which gives a small number of NAT IP addresses per region for outbound communications and lets VMs reach the internet without their own external IP addresses.
- The source notes that Google Cloud firewall rules are stateful: if a connection is allowed between a source and a target or a target and a destination, all subsequent traffic in either direction is allowed as long as the connection is active.

#### Reuse IP addresses across VPCs with Cloud NAT
- IP addresses can be reused across VPCs when Cloud NAT for NCC is enabled; inter-VPC Cloud NAT is available when VPCs are connected using NCC VPC spokes. If VPC IP addresses overlap with ranges in external networks, enable Hybrid NAT; only connections initiated from workloads in Google Cloud towards external networks are translated.

#### Use private DNS zones for name resolution
- Use private zones on Cloud DNS so services resolve within your VPC network with internal IP addresses without exposing the mapping outside.
- Use split horizon DNS to map services to different IP addresses inside and outside the VPC network (for example a service exposed through network load balancing from the internet, with internal load balancing serving the same DNS name inside).

### API access for Google managed services

#### Use the default internet gateway where possible
- Access from VPC resources to Google APIs follows the default internet gateway next-hop; despite the name, the traffic path from instances to Google APIs remains within Google's network.
- By default only VM instances with an external IP address can communicate with Google APIs and services. For instances without an external IP, set up Private Service Connect endpoints or use Private Google Access per subnet; this doesn't slow down communications for Google APIs.
- GKE automatically enables Private Google Access on subnets where nodes are deployed, so nodes without an external IP can access Google managed services.

#### Add explicit routes for Google APIs if you need to modify the default route
- If the default route (`0.0.0.0/0`) doesn't use the default internet gateway next-hop (for example when you must inspect all traffic through an on-premises device), configure explicit routes for the destination IP address ranges used by Google APIs with the default internet gateway as next hop.

#### Deploy instances that use Google APIs on the same subnet
- Deploy instances needing Google APIs on the same subnet and enable Private Google Access for instances without external IPs, or set up Private Service Connect endpoints.
- For on-premises access using Private Google Access, use Private Google Access for on-premises hosts to reach some Google services over private IP ranges. Check which services are supported before activating, because other Google APIs will be unreachable through the provided IP addresses; it can require additional DNS configuration such as DNS Views. For on-premises access using Private Service Connect endpoints, see "Access the endpoint from on-premises hosts".

## Options / Props

### Three-tier target-filtering rules (network tags `web`, `app`, `db`)

| Rule | Configuration |
|---|---|
| Rule 1: Permit end-users → web tier | **Targets** : **Specified target tags** **Target tags** : **web** **Source filter** : **IP ranges** **Source IP ranges** : **0.0.0.0/0** |
| Rule 2: Permit web tier → app tier | **Targets** : **Specified target tags** **Target tags** : **app** **Source filter** : **Source tags** **Source tags** : **web** |
| Rule 3: Permit app tier → database tier | **Targets** : **Specified target tags** **Target tags** : **db** **Source filter** : **Source tags** **Source tags** : **app** |

### Identifying VMs for firewall rules

| Mechanism | Access-controlled | Notes |
|---|---|---|
| Network tags (target tags) | No | Can be changed by someone with the `instanceAdmin` role while VMs are in service |
| Tags | Yes | Recommended where possible |
| Service accounts | Yes | One per instance; changeable only while the VM is stopped; recommended where possible |

### Internet access choices

| Need | Use |
|---|---|
| Outbound access, traffic downloadable over HTTP(S), identity controls wanted | Secure Web Proxy |
| Other outbound access, fixed outbound IPs | Cloud NAT |
| Private access to Google APIs without internet | Private Service Connect endpoints or Private Google Access |

## Notes

- Source inconsistency: the subnet isolation example sets the source filter to "Subnets" and the subnets to "Select subnet by name (example: subnet-1)". VPC firewall rules have no subnet source. The Cloud NGFW documentation (https://docs.cloud.google.com/firewall/docs/firewalls, retrieved 2026-11-30) lists the sources for ingress rules as the default source range, "Source IPv4 ranges: A list of IPv4 addresses in CIDR format.", "Source IPv6 ranges: A list of IPv6 addresses in CIDR format.", source network tags, source service accounts, and combinations of ranges with tags or service accounts. To permit traffic between VMs in `subnet-1`, keep the target tag `subnet-1` and set the source to the subnet's IP address ranges (for example, Source filter: IPv4 ranges with the subnet's CIDR), or to the source network tag `subnet-1`. Cloud NGFW firewall rules are covered by gcp-networking.
- The three-tier example rule 1 uses source IP range `0.0.0.0/0`, which opens the instances tagged `web` to traffic from any source IP address; rules 2 and 3 restrict the `app` and `db` tiers to source tags (`web` and `app`). The source's rules do not specify protocols or ports; when you create them, limit each rule to the protocols and ports that the tier serves (for example, only the web ports on rule 1).
- The Identifying VMs and Internet access choices tables in Options / Props summarize the source's prose; the source has no such tables.
- Cloud NGFW, Cloud NAT, Cloud DNS, Private Google Access, Private Service Connect, VPC Service Controls, Cloud Armor, and IAP product setup belongs to the `gcp-networking`, `gcp-security`, and `gcp-load-balancing` skills.
- Source: https://docs.cloud.google.com/architecture/best-practices-vpc-design (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: the source says "Google Kubernetes Engine (GKE) automatically enables Private Google Access on subnets where nodes are deployed"; the GKE network isolation documentation (https://docs.cloud.google.com/kubernetes-engine/docs/concepts/network-isolation, retrieved 2026-11-30) states that in a Shared VPC network Private Google Access must be enabled manually for private nodes. An implementer must enable Private Google Access on the Shared VPC subnets and must not assume GKE does it there. GKE is covered by gcp-gke.

## Related

- [best-practices-vpc-design-foundations.md](./best-practices-vpc-design-foundations.md)
- [best-practices-vpc-design-connectivity.md](./best-practices-vpc-design-connectivity.md)
- [best-practices-vpc-design-visibility-reference.md](./best-practices-vpc-design-visibility-reference.md)
