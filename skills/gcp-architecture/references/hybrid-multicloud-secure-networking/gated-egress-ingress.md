---
source: https://docs.cloud.google.com/architecture/hybrid-multicloud-secure-networking-patterns/gated-egress-ingress
---

# Gated egress and gated ingress

Combines gated egress and gated ingress for scenarios that demand bidirectional usage of selected APIs between workloads running in Google Cloud, private on-premises environments or other clouds. API gateways, Private Service Connect endpoints or load balancers expose specific APIs and optionally provide authentication, authorization and API call audits.

## Signature / Usage

### The pattern

- Key distinction from the meshed pattern: it applies to scenarios that solely require bidirectional API usage, or communication with specific IP address sources and destinations (for example an application published through a Private Service Connect endpoint). Because communication is restricted to the exposed APIs or specific IPs, the networks across environments don't need to align in the design.
- Common scenarios (not limited to): mergers and acquisitions; application integrations with partners; integrations between applications and services of an organization whose organizational units manage their own applications in different environments.
- Communication:
  - Workloads in Google Cloud communicate with the API gateway (or specific destination IP addresses) using internal IP addresses. Other systems in the private environment can't be reached.
  - Workloads in other environments communicate with the Google Cloud-side API gateway (or a specific published endpoint IP address) using internal IP addresses. Other systems in Google Cloud can't be reached.

### Architecture

- Deploy workloads in a VPC (or shared VPC) in Google Cloud without exposing them directly to the internet.
- Extend the Google Cloud network to other environments with a suitable hybrid and multicloud connectivity pattern so they can use internal IP addresses.
- Optionally, by enabling access to specific target IP addresses, use a transit VPC to add a perimeter security layer outside the application VPC; Cloud Next Generation Firewall or NVAs with NGFWs at the transit VPC can inspect traffic and allow or prohibit access to certain APIs from specific sources before reaching the application VPC.
- Access APIs through an API gateway or a load balancer as a proxy layer, abstraction and facade. For applications consumed as APIs, Private Service Connect can provide an internal IP address for the published application.
- All environments use overlap-free RFC 1918 IP address space.
- A common application: deploy application backends (or a subset) in Google Cloud while hosting other backend and frontend components on-premises or in other clouds (tiered hybrid or partitioned multicloud). As applications migrate, dependencies and preferences for specific cloud services emerge, sometimes distributing applications across providers.
- For distributed applications, external Cloud Load Balancing hybrid and multicloud connectivity can terminate user requests and route them to frontends or backends in other environments over a hybrid network connection, enabling gradual distribution of components. Requests from the frontend to backend services in Google Cloud communicate securely over the hybrid network connection via an internal load balancer (ILB).
- This design helps with: two-way communication using predefined APIs on both sides; global frontends for internet-facing applications using advanced load balancing and security capabilities distributed at PoPs (reduce capital expenses and simplify operations using serverless managed services; optimize connections to backends globally for speed and latency, where Cross-Cloud Network enables multicloud communication over optimal private connections; cache high-demand static content with Cloud CDN; secure global frontends with Google Cloud Armor's globally distributed WAF and DDoS mitigation).
- Optionally incorporate Private Service Connect for private, fine-grained access to Google Cloud service APIs or published services from other environments without traversing the public internet.

### Variations

The gated egress and gated ingress patterns can be combined with other approaches to meet different design requirements, while still considering the communication requirements of this pattern. The patterns offer three options: distributed API gateways; bidirectional API communication using Private Service Connect; bidirectional communication using Private Service Connect endpoints and interfaces.

### Variation: Distributed API gateways

- In scenarios like partitioned multicloud, applications or components are built in different environments (including on-premises); the common requirement is to route client requests directly to the environment hosting the application (or frontend component), which needs a local load balancer or API gateway, possibly with specific API platform capabilities.
- Apigee and Apigee Hybrid address this with a localized API gateway in each environment, with API platform management centralized in Google Cloud. It helps enforce strict access control where only pre-approved IP addresses (target and destination APIs or Private Service Connect endpoint IP addresses) can communicate between Google Cloud and other environments.
- Two communication paths: client requests arrive directly at the frontend in the environment that hosts it; API gateways and proxies in each environment handle client and application API requests in different directions (the gateway in Google Cloud (Apigee) exposes components hosted in Google Cloud; the gateway in another environment (Hybrid) exposes components hosted there).
- Optionally use a transit VPC to separate concerns and perform security inspection and hybrid connectivity in a separate VPC. To maintain end-to-end reachability: IP addresses for target APIs must be advertised to the other environments where clients are hosted; IP addresses of the hosts that communicate with target APIs (for example the API requester) have to be advertised to the environment where the target API resides, except when communication goes through a load balancer, proxy, Private Service Connect endpoint or NAT instance.
- To extend connectivity to the remote environment the design uses direct VPC peering with custom route exchange, routing specific API requests from the application VPC through the transit VPC. Alternatively use a Private Service Connect endpoint in the application VPC associated with a load balancer with a hybrid network endpoint group backend in the transit VPC.

### Variation: Bidirectional API communication using Private Service Connect

- Use it when an API gateway like Apigee isn't needed immediately (or is added later) but applications in different environments must integrate, for example after an acquisition, with workloads in Google Cloud, on-premises or other clouds that must avoid IP address overlap.
- Private Service Connect provides a private address for applications consumed as APIs, enabling secure access across regions and over hybrid connectivity, and facilitating integration of resources from diverse clouds and on-premises, including where an API gateway isn't used or planned.
- With Private Service Connect and Cloud Load Balancing you can achieve two distinct communication paths, each initiated from a different direction for a separate connectivity purpose, ideally through API calls. All Private Service Connect design considerations and recommendations in this guide apply; for additional Layer 7 inspection integrate NVAs (at the transit VPC); it can be used with or without API gateways. The two paths are independent connections and don't illustrate two-way communication of a single connection or flow.

### Variation: Bidirectional communication using Private Service Connect endpoints and interfaces

- A Private Service Connect endpoint exposes a service in a producer VPC to a consumer VPC, extendable to on-premises or another cloud over hybrid connectivity. Sometimes the hosted service also needs private communication, for example retrieving data from sources hosted in or outside the consumer VPC.
- Private Service Connect interfaces let a service producer VM instance access a consumer's network by sharing a network interface while maintaining separation of producer and consumer roles; the application VM can access consumer resources as if they were local. The interface is a network interface attached to the consumer (transit) VPC; external destinations reachable from that VPC (including on-premises over hybrid connectivity) can be reached.
- If the consumer VPC belongs to an external organization such as a third party, you typically can't secure communication to the interface in the consumer VPC; then define security policies in the guest OS of the Private Service Connect interface VM (see Configure security for Private Service Connect interfaces), or consider an alternative approach if it doesn't comply with your security compliance or standards.

### Best practices

- When client requests from the internet must be received locally by a frontend in a private on-premises or other cloud environment, consider Apigee Hybrid as the API gateway; it also facilitates migration to a fully Google Cloud-hosted environment while maintaining the API platform (Apigee). (The source's text reads "Hybrid" for Apigee Hybrid in this bullet.)
- To minimize latency and optimize cost for high volumes of outbound data transfers to other environments in long-term or permanent hybrid or multicloud setups: use Cloud Interconnect or Cross-Cloud Interconnect; terminate user connections at the targeted frontend in the appropriate environment using Apigee Hybrid.
- Where applicable use Apigee Adapter for Envoy with an Apigee Hybrid deployment with Kubernetes.
- Before designing connectivity and routing paths, identify what traffic or API requests need to be directed to a local or remote API gateway, and the source and destination environments.
- Use VPC Service Controls (service perimeters at project or VPC network level) to protect Google Cloud services and mitigate data exfiltration; you can extend service perimeters to a hybrid environment over an authorized VPN or Cloud Interconnect.
- Use VPC firewall rules or firewall policies to control network-level access to Private Service Connect resources through the endpoint (for example outbound firewall rules at the consumer VPC restricting VM access to the IP or subnet of your endpoints).
- When using a Private Service Connect interface, "you must protect the communication to the interface by configuring security for the Private Service Connect interface."
- If a workload in a private subnet requires internet access, use Cloud NAT to avoid assigning an external IP address; for outbound web traffic use Secure Web Proxy.
- Review the general best practices.

## Notes

- Private Service Connect, Cloud NAT, VPC peering belong to `gcp-networking`; VPC Service Controls to `gcp-security`; Cloud Load Balancing hybrid NEGs to `gcp-load-balancing`; Apigee to `gcp-apigee` (API proxies and policies) and `gcp-apigee-ops` (provisioning, networking and Apigee hybrid).
- Source: https://docs.cloud.google.com/architecture/hybrid-multicloud-secure-networking-patterns/gated-egress-ingress (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [gated-patterns.md](./gated-patterns.md)
- [gated-egress.md](./gated-egress.md)
- [gated-ingress.md](./gated-ingress.md)
- [meshed-pattern.md](./meshed-pattern.md)
