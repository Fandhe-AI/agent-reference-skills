---
source: https://docs.cloud.google.com/architecture/network-secure-intra-cloud-access
---

# Networking for secure intra-cloud access: Reference architectures

Part of the series on networking and security architectures for enterprises migrating data center workloads to Google Cloud. Intra-cloud workloads reside in VPC networks and connect to other Google Cloud resources, possibly consuming native services like BigQuery. The security perimeter comes from first-party and third-party capabilities such as firewalls, VPC Service Controls and network virtual appliances. Many workloads span several VPC networks whose boundaries must be secured.

## Signature / Usage

### Lift-and-shift architecture

Moving established workloads to the cloud as is.

#### Cloud NGFW

- Establish a secure perimeter with Cloud Next Generation Firewall; use Tags, service accounts and network tags to apply fine-grained firewall rules to VMs. Implementation guidelines: "Manage traffic with Google Cloud firewall rules" in the VPC design best practices (https://docs.cloud.google.com/architecture/best-practices-vpc-design) and "Network firewall policies" in the enterprise foundations blueprint (https://docs.cloud.google.com/architecture/blueprints/security-foundations/networking#network_firewall_policies).
- Firewall policy rules logging audits and verifies the effects of firewall rule settings. VPC Flow Logs support network forensics and can be streamed (Pub/Sub) to integrate with a SIEM for real-time monitoring, event correlation, analysis and security alerts.
- Firewall rules can use network tags to restrict traffic among VMs in a VPC network (fine-grained egress control).

#### Network virtual appliance

- An NVA is a VM with security functions such as WAF or security application-level firewalls. NVAs with multiple network interfaces can bridge VPC networks and implement security functions for traffic between VPC networks, especially in a hub-spoke configuration (for example a centralized appliance in a Shared VPC network).
- To let the NVA forward packets, "enable IP forwarding" when you create the VM; this disables packet source and destination checking (anti-spoofing). You must also configure the required static routes with the next hop as the instance name or internal IP address (see "Considerations for next hop instances": https://docs.cloud.google.com/vpc/docs/static-routes#next-hop-vm-only).

#### Cloud IDS

- Native security inspection and logging by mirroring traffic from a subnet; inspects and monitors a wide variety of threats at the network and application layers.
- Create Cloud IDS endpoints in your VPC network; they monitor ingress and egress traffic and intra-VPC traffic using built-in packet mirroring. You must enable private services access to connect to the service producer project (the Google-managed project) hosting the Cloud IDS processes.
- In hub-and-spoke architectures, traffic from each spoke can be mirrored to Cloud IDS instances. Cloud IDS can be secured in your VPC Service Controls service perimeter with an additional step (see supported products).

#### Network Connectivity Center

An orchestration framework that simplifies network connectivity among resources connected to a central hub. Supported network types include Google Cloud VPC networks; on-premises and other cloud networks using Cloud Interconnect or HA VPN; encrypted connections anchored by VMs. NCC is the control plane; connections to networks are spokes; connect networks in a full-mesh or hub-and-spoke topology.

#### VPC Network Peering

For applications spanning multiple VPC networks (same project or organization), peering keeps traffic within Google's network, not the public internet. Hub-and-spoke is a popular model, useful when applications need a common set of services (such as logging or authentication) or the enterprise needs common security policies for traffic exiting through the hub. See "Cross-Cloud Network inter-VPC connectivity using VPC Network Peering" (https://docs.cloud.google.com/architecture/ccn-distributed-apps-design/ccn-vnp-vpn-ra).

#### Shared VPC

- Maintains centralized control over subnets, routes and firewalls in host projects, enabling least privilege for network administration, auditing and access control: delegate network administration to network and security administrators, and give instance administrators the ability to create and manage VMs through service projects, without allowing network-impacting changes in the Shared VPC network.
- More isolation: two VPC networks in two host projects, each with multiple service projects (one production, one testing).

### Hybrid services architecture

Cloud-native services that supplement lift-and-shift and make a VPC-segmented environment easier to manage at scale.

#### Private Service Connect

Surfaces a service hosted in one VPC network in another; the services needn't be hosted by the same organization resource. Two uses: Google APIs, or services hosted in other VPC networks.

- Google APIs: expose them with a Private Service Connect endpoint in your VPC network, to a bundle of global Google APIs; or use a Private Service Connect backend to access a single Google API, extending load balancer security features to API services.
- Between VPC networks or entities: a producer offers services to a consumer in another VPC network (same or different organization); a producer network can support multiple consumers; the consumer sends traffic to an endpoint in its own VPC network, which forwards to the producer network. Note: with forwarding rules, the consumer's source IP is translated by SNAT to an IP from a Private Service Connect subnet; to retain the consumer connection IP information you must configure that option (see "Consumer connection information": https://docs.cloud.google.com/vpc/docs/about-vpc-hosted-services#proxy-protocol).
- Private services access: "Private Service Connect is the recommended way for a service producer to provide a service to a service consumer." It doesn't support all services; use private services access for the listed services (https://docs.cloud.google.com/vpc/docs/private-services-access#private-services-supported-services).

#### VPC serverless access connector

Handles traffic between a serverless environment and your VPC network; attached to a specific VPC network and region; configure serverless services to use it for outbound traffic, specified by a subnet or CIDR range (traffic into the VPC originates from it). Supported in every region that supports Cloud Run, Cloud Run functions or the App Engine standard environment.

#### Direct VPC egress

Lets a Cloud Run service send traffic to a VPC network without a Serverless VPC Access connector.

#### VPC Service Controls

- Prevents data exfiltration from services such as Cloud Storage or BigQuery by blocking unauthorized access from the internet or from projects outside a security perimeter. Example: if human error or incorrect automation sets IAM policies wrongly so resources become publicly accessible, services inside the perimeter still block ingress access "even if IAM policies allow access."
- Perimeters can be based on client attributes such as identity type (service account or user) and network origin (IP address or VPC network).
- Mitigates: access from unauthorized networks using stolen credentials; data exfiltration by malicious insiders or compromised code; public exposure of private data caused by misconfigured IAM policies.
- A perimeter can extend to hybrid environments using private access services; ingress and egress rules enable communication between two service perimeters. See "Design and architect service perimeters" (https://docs.cloud.google.com/vpc-service-controls/docs/architect-perimeters) and "Supported products and limitations" (https://docs.cloud.google.com/vpc-service-controls/docs/supported-products).

### Zero Trust Distributed Architecture

- Network perimeter controls are necessary but not sufficient for least privilege and defense in depth. Zero Trust Distributed Architectures build on, but don't solely rely on, the perimeter edge: microservices with per-service enforcement of security policy, strong authentication and workload identity. Implemented as services managed by Cloud Service Mesh.
- Cloud Service Mesh provides an out-of-the-box mTLS microservice mesh built on Istio foundations, set up with an integrated flow. Managed Cloud Service Mesh (Google-managed data and control planes) is supported on GKE; an in-cluster control plane is also available, suitable for other environments such as Google Distributed Cloud or GKE Multi-Cloud. It manages identity and certificates and provides an Istio-based authorization policy model.
- It relies on fleets for multi-cluster service deployment configuration and identity. In a flat (or shared) VPC network environment there are no special connectivity requirements beyond firewall configuration; across separate VPC networks or networking environments (for example across Cloud Interconnect) you also need an east-west gateway. Networking best practices are those of "Best practices for GKE networking".
- Integration with Identity-Aware Proxy (IAP): fine-grained access policies controlling user access to a workload by attributes of the originating request (user identity, IP address, device type), enabling an end-to-end zero-trust environment.
- Consider GKE cluster requirements when using Cloud Service Mesh (see the Requirements section of "Single project installation on GKE").

## Options / Props

| Pattern | Building blocks named |
|---|---|
| Lift-and-shift | Cloud NGFW (Tags, service accounts, network tags), firewall policy rules logging, VPC Flow Logs, network virtual appliances, Cloud IDS, NCC, VPC Network Peering, Shared VPC |
| Hybrid services | Private Service Connect (endpoints and backends for Google APIs; service attachments between VPCs), private services access, VPC serverless access connector, Direct VPC egress, VPC Service Controls |
| Zero-trust distributed | Cloud Service Mesh (managed or in-cluster control plane), fleets, east-west gateway, IAP |

## Notes

- The source repeats the name Cloud Service Mesh in its sentence about implementing Zero Trust Distributed Architectures as managed services; this page names it once.
- Source inconsistency: the source says "You can use Tags, service accounts, and network tags to apply fine-grained firewall rules to VMs"; the Cloud NGFW tags documentation (https://docs.cloud.google.com/firewall/docs/tags-firewalls-overview, retrieved 2026-11-30) states that network tags can be used only in VPC firewall rules, as sources of ingress rules and as targets of ingress or egress rules, while IAM-governed secure tags are the tags used by Cloud NGFW rules. Do not assume network tags work in network firewall policies; use secure tags there. Cloud NGFW is covered by gcp-networking.
- Source inconsistency: the source says "ingress access to the resources is blocked, even if IAM policies allow access"; the VPC Service Controls documentation (https://docs.cloud.google.com/vpc-service-controls/docs/overview, retrieved 2026-11-30) states that internet access to resources in a perimeter is denied by default but can be enabled with ingress rules or access levels based on source IP address, identity or source project, and that a client outside the perimeter reaches resources inside it only if an ingress policy allows it. Do not assume a perimeter blocks every ingress request; review ingress rules and access levels, which can allow requests that IAM also allows. VPC Service Controls is covered by gcp-security.
- The table in Options / Props summarizes the source's prose; the source has no such table.
- Product setup belongs to `gcp-networking`, `gcp-security` (VPC Service Controls, IAP), `gcp-run` (serverless connectors, Direct VPC egress) and `gcp-gke` (Cloud Service Mesh, fleets).
- Source: https://docs.cloud.google.com/architecture/network-secure-intra-cloud-access (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [network-architecture.md](./network-architecture.md)
- [network-application-delivery.md](./network-application-delivery.md)
- [network-hybrid-multicloud.md](./network-hybrid-multicloud.md)
