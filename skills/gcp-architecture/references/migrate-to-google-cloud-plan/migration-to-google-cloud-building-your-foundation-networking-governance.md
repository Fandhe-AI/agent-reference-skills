---
source: https://docs.cloud.google.com/architecture/migration-to-google-cloud-building-your-foundation
---

# Migrate to Google Cloud: plan and build your foundation (connectivity, security, logging, governance)

The connectivity and networking decisions for a migration foundation (connectivity availability, MTU, DNS, data transfer charges, automation), plus pointers for security, logging, and governance (naming, labels, tags, security marks).

## Signature / Usage

### Connectivity and networking

- Design the network with the landing zone guidance: "Decide the network design for your Google Cloud landing zone" and "Implement your Google Cloud landing zone network design". If the source environment is another cloud provider, see "Patterns for connecting other cloud service providers with Google Cloud".
- When migrating production data and workloads, consider how the availability of the connectivity solution can affect success; for example Cloud Interconnect supports a production-level SLA if you provision it according to specific topologies.
- When migrating data, adjust the maximum transmission unit (MTU) to account for protocol overhead so data is transferred efficiently and accurately and to avoid delays from fragmentation and network performance issues. For example with Cloud VPN you might need a lower MTU to accommodate the VPN protocol overhead in each transmission unit.
- To avoid connectivity issues: ensure DNS records resolve across the source environment and the Google Cloud environment; ensure network routes between them correctly propagate across environments.
- To provision and use your own public IPv4 addresses in VPCs, see Bring your own IP address.

#### Understand DNS options

- Cloud DNS can serve as your public DNS server (see Cloud DNS best practices). To customize responses by source or destination, use DNS policies (for example forward queries to existing DNS servers or override private DNS responses by query name).
- Internal DNS is included with your VPC: instead of manually migrating and configuring your own DNS servers, use it for your private network.

#### Understand data transfer

- On-premises networking has a fixed upfront capital expenditure (routers, switches, cabling); in the cloud you are billed for data transfer. Three ways you are charged:
  - **Ingress traffic**: traffic entering from outside (public internet, on-premises, other clouds). Free for most services; services that handle internet-facing traffic management such as Cloud Load Balancing, Cloud CDN and Google Cloud Armor charge based on how much ingress traffic they handle.
  - **Egress traffic**: traffic leaving Google Cloud in any way; charges apply to many services, including Compute Engine, Cloud Storage, Cloud SQL and Cloud Interconnect.
  - **Regional and zonal traffic**: traffic crossing regional or zonal boundaries can incur bandwidth charges, which can impact disaster recovery and high availability design (for example sending traffic to a database replica in another zone incurs cross-zonal charges).

#### Automate and control your network setup

- The physical network layer is virtualized and deployed with software-defined networking (SDN). To configure consistently and repeatably, understand how to automatically deploy and tear down environments with IaC tools such as Terraform.

### Security

- Managing and securing systems on Google Cloud, and the tools used, differ from on-premises; the approach changes and evolves over time. The responsibilities you share with Google might differ from your current provider's; understanding this is critical for continued security and compliance. "Strong, verifiable security and regulatory compliance are often intertwined, and begin with strong management and oversight practices, consistent implementation of Google Cloud best practices, and active threat detection and monitoring."
- See "Decide the security for your Google Cloud landing zone".

### Monitoring, alerting, and logging

- See "Centrally aggregate audit logs" and the best practices for protecting access to sensitive logs.

### Governance

Questions: How can you ensure users support and meet compliance needs and align with business policies? What strategies maintain and organize users and resources?

- Governance is critical for reliability, security and maintainability. Left unchecked, entropy increases and can cause cloud sprawl and other maintainability challenges. Disciplined planning and enforcement of naming conventions, labeling strategies, access controls, cost controls and service levels is an important part of the migration strategy; developing a governance strategy also creates alignment among stakeholders and leadership.
- **Support continuous compliance**: establish a consistent resource naming and grouping strategy. Methods for annotating and enforcing policies:
  - Security marks: classify resources for security insights from Security Command Center and to enforce policies on groups of resources.
  - Labels: track resource spend in Cloud Billing and give extra insights in Cloud Logging.
  - Tags for firewalls: define sources and targets in global and regional network firewall policies.
- See "Risk and compliance as code".

## Options / Props

### Network traffic charge types

| Type | Definition | Charging |
|---|---|---|
| Ingress | Traffic entering Google Cloud from outside | Free for most services; Cloud Load Balancing, Cloud CDN and Google Cloud Armor charge by ingress traffic handled |
| Egress | Traffic leaving Google Cloud in any way | Charged for many services (Compute Engine, Cloud Storage, Cloud SQL, Cloud Interconnect) |
| Regional and zonal | Traffic crossing regional or zonal boundaries | Can incur bandwidth charges; affects DR and HA design |

### Resource annotation methods

| Method | Use |
|---|---|
| Security marks | Classify resources for Security Command Center insights; enforce policies on groups; since April 15, 2025 marks no longer affect how Security Health Analytics processes assets (use muting to suppress findings) |
| Labels | Track spend in Cloud Billing; extra insights in Cloud Logging |
| Tags for firewalls | Sources and targets in global and regional network firewall policies |

## Notes

- Security marks: the source says security marks let you classify resources "to provide security insights from Security Command Center, and to enforce policies on groups of resources"; the Security Command Center deprecations page (https://docs.cloud.google.com/security-command-center/docs/deprecations, retrieved 2026-11-30) lists "Security Health Analytics use of security marks for asset allowlists" as deprecated on June 26, 2023 and shut down on or after April 15, 2025, and states that "After April 15, 2025, you can still apply security marks to assets, but they no longer affect the way that Security Health Analytics processes assets." For activations that began on or after June 26, 2023 it directs you to "use the mute feature to suppress findings for certain assets". Use security marks to classify and search resources and findings, and use muting to suppress findings; do not rely on marks to change how Security Health Analytics treats assets. Security Command Center is covered by gcp-security-compliance.
- Source: https://docs.cloud.google.com/architecture/migration-to-google-cloud-building-your-foundation (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Network product setup belongs to gcp-networking (Cloud DNS, Cloud Interconnect, Cloud VPN) and gcp-load-balancing; Security Command Center to gcp-security-compliance; Terraform to gcp-iac (plain-text references only). Pricing: see the Google Cloud pricing pages.

## Related

- [migration-to-google-cloud-building-your-foundation-concepts.md](./migration-to-google-cloud-building-your-foundation-concepts.md)
- [migration-to-google-cloud-minimize-costs.md](./migration-to-google-cloud-minimize-costs.md)
