---
source: https://docs.cloud.google.com/architecture/hybrid-multicloud-secure-networking-patterns/general-best-practices
---

# General best practices for hybrid and multicloud networking patterns

Cross-pattern recommendations for cloud identities, resource hierarchy, landing zone networks, connectivity, firewalls, DNS, API exposure, load balancing, encryption, IP addressing, Private Service Connect and reliability.

## Signature / Usage

### Design validation

- When designing and onboarding cloud identities, resource hierarchy and landing zone networks, consider the Landing zone design in Google Cloud recommendations and the security best practices of the enterprise foundations blueprint. Validate the selected design against: Best practices and reference architectures for VPC design; Decide a resource hierarchy for your Google Cloud landing zone; Well-Architected Framework: Security, privacy, and compliance.

### Connectivity, VPC and identity

- When choosing a hybrid or multicloud connectivity option, consider SLAs, performance, security, cost, reliability and bandwidth (see Choosing a Network Connectivity product and Patterns for connecting other cloud service providers with Google Cloud).
- Use shared VPC networks instead of multiple VPC networks when appropriate and aligned with resource hierarchy requirements.
- Follow the best practices for planning accounts and organizations.
- Where applicable, establish a common identity between environments so systems can authenticate securely across boundaries.
- To securely expose applications to corporate users in a hybrid setup, follow the recommended ways to integrate Google Cloud with your identity management system (also see Patterns for authenticating workforce users in a hybrid environment).
- Consider IPv6 addressing early when designing on-premises and cloud environments, and account for which services support it (the referenced blog summarizes services supported when it was written).

### Firewalls and layered security

- Use service-account-based filtering over network-tag-based filtering if you need strict control over how firewall rules are applied to VMs.
- Use firewall policies when grouping several firewall rules so they can be updated at once; policies can be hierarchical.
- Use geo-location objects in firewall policy to filter external IPv4 and IPv6 traffic by geographic location or region.
- Use Threat Intelligence for firewall policy rules to allow or block traffic based on Threat Intelligence data, such as known malicious IP addresses or public cloud IP address ranges (for example allow traffic only from specific public cloud ranges if your services communicate only with that public cloud).
- Always design cloud and network security with a multilayer approach, considering additional layers such as Google Cloud Armor, Cloud Intrusion Detection System, Cloud Next Generation Firewall IPS and Threat Intelligence for firewall policy rules, which help filter, inspect and monitor a wide variety of threats at network and application layers.

### DNS

- Deciding where DNS resolution is performed in a hybrid setup: "we recommend using two authoritative DNS systems for your private Google Cloud environment and for your on-premises resources that are hosted by existing DNS servers in your on-premises environment" (see Choose where DNS resolution is performed).

### API exposure and load balancing

- Where possible, always expose applications through APIs using an API gateway or load balancer; consider an API platform like Apigee as an abstraction or facade for backend service APIs combined with security capabilities, rate limiting, quotas and analytics.
- An API platform (gateway or proxy) and Application Load Balancer aren't mutually exclusive; using both can be more robust and secure. With Cloud Load Balancing and API gateways you can: deliver high-performing APIs with Apigee and Cloud CDN (reduce latency, host APIs globally, increase availability for peak traffic seasons); implement advanced traffic management; use Cloud Armor as DDoS protection, WAF and network security for APIs; manage efficient load balancing across gateways in multiple regions.
- To determine which Cloud Load Balancing product to use, first determine the traffic type your load balancers must handle (see Choose a load balancer).
- When Cloud Load Balancing is used, use its application capacity optimization abilities where applicable (see Optimize application latency with load balancing for a latency deep dive).

### Encryption and capacity

- "While Cloud VPN encrypts traffic between environments, with Cloud Interconnect you need to use either MACsec or HA VPN over Cloud Interconnect to encrypt traffic in transit at the connectivity layer." You can also consider service layer encryption using TLS.
- If you need more traffic volume over VPN hybrid connectivity than a single VPN tunnel supports, consider the active/active HA VPN routing option.
- For long-term hybrid or multicloud setups with high outbound data transfer volumes, consider Cloud Interconnect or Cross-Cloud Interconnect (optimize performance and might reduce outbound data transfer charges for traffic that meets certain conditions).
- When choosing between Cloud Interconnect, Direct Peering or Carrier Peering to connect to Google Cloud resources, "we recommend using Cloud Interconnect, unless you need to access Google Workspace applications."

### IP addressing

- Allow enough IP address space from your existing RFC 1918 space to accommodate cloud-hosted systems.
- If technical restrictions require keeping your IP address range: use the same internal IP addresses for on-premises workloads while migrating them to Google Cloud using hybrid subnets; or provision and use your own public IPv4 addresses for Google Cloud resources using bring your own IP (BYOIP).

### Internet-facing and Private Service Connect

- If the solution exposes a Google Cloud-based application to the public internet, consider the recommendations in Networking for internet-facing application delivery.
- Where applicable, use Private Service Connect endpoints to let workloads in Google Cloud, on-premises or another cloud with hybrid connectivity privately access Google APIs or published services using internal IP addresses in a fine-grained fashion.
- When using Private Service Connect, you must control: who can deploy Private Service Connect resources; whether connections can be established between consumers and producers; which network traffic is allowed to access those connections (see Private Service Connect security).

### Reliability and visibility

- Perform a comprehensive assessment of the required reliability of the applications across environments to meet availability and resilience objectives; understand the reliability capabilities and design principles of your cloud provider (see Google Cloud infrastructure reliability).
- Cloud network visibility and monitoring are essential for reliable communications; Network Intelligence Center provides a single console for network visibility, monitoring and troubleshooting.

## Notes

- Firewall, Cloud IDS, Network Intelligence Center, Private Service Connect, DNS and Interconnect product setup belongs to `gcp-networking`; Cloud Armor to `gcp-security`; load balancers to `gcp-load-balancing`.
- Source inconsistency: the source says to use "geo-location objects" and "Threat Intelligence for firewall policy rules" in firewall policy; the Cloud NGFW documentation (https://docs.cloud.google.com/firewall/docs/ngfw_tiers, retrieved 2026-11-30) states that geolocation objects and Threat Intelligence lists are Cloud NGFW Standard tier features, billed at the Standard rate (or the highest tier used in a rule). Do not assume they are available or free without the Standard tier. Cloud NGFW is covered by gcp-networking.
- Source inconsistency: the source says to use "service-account-based filtering over network-tag-based filtering"; the VPC firewall documentation (https://docs.cloud.google.com/firewall/docs/firewalls, retrieved 2026-11-30) states that service account rules apply to the GKE node, not the Pod, that GKE Workload Identity Federation service accounts cannot be used, and that network tags and service accounts cannot be mixed in one rule. Do not use service-account filtering for Pod-level control, and keep each rule to tags or service accounts. VPC firewall rules are covered by gcp-networking.
- Source: https://docs.cloud.google.com/architecture/hybrid-multicloud-secure-networking-patterns/general-best-practices (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [hybrid-multicloud-secure-networking-patterns.md](./hybrid-multicloud-secure-networking-patterns.md)
- [design-considerations.md](./design-considerations.md)
- [mirrored-pattern.md](./mirrored-pattern.md)
