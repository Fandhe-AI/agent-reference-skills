---
source: https://docs.cloud.google.com/architecture/best-practices-vpc-design
---

# VPC Design Best Practices: Logging, Monitoring, Visibility, and Reference Architectures

Logging and visibility recommendations (VPC Flow Logs tuning, Network Intelligence Center) and five reference architectures that illustrate the best practices. Part of the VPC best practices guide; see [best-practices-vpc-design-foundations.md](./best-practices-vpc-design-foundations.md).

## Signature / Usage

### Logging, monitoring, and visibility

#### Tailor logging for specific use cases and intended audiences
- Use VPC Flow Logs for network monitoring, forensics, real-time security analysis, and expense optimization. Enable or disable them at the subnet level; if enabled for a subnet, they collect data from all VM instances in it.
- The logs record a sample of network flows VM instances send and receive. Your logging use cases determine which subnets need logging and for how long.
- Flow logs are aggregated by connection at 5-second intervals from Compute Engine VMs and exported in real time; view them in Cloud Logging and export to any destination Cloud Logging export supports.
- The logs ingestion page in Logging tracks volume and lets you disable all ingestion or exclude entries to minimize charges over your monthly allotment.
- "Logs are a critical part of both operational and security success, but they aren't useful unless you review them and take action." Tailor logs for their intended audience.

#### Increase log aggregation interval for VPC networks with long connections
- For networks with mostly long-lived connections, set the log aggregation interval to 15 minutes to greatly reduce the number of logs and enable quicker, simpler analysis. Example workflow: network monitoring (network diagnosis; filtering flow logs by VMs and applications to understand traffic changes; analyzing traffic growth to forecast capacity).

#### Use VPC Flow Logs sampling to reduce volume
- Sampling reduces volume while still letting you see low-level samples and aggregated views. Example workflow: understanding network usage and optimizing traffic expense (estimating traffic between regions and zones; estimating traffic to specific countries on the internet; identifying top talkers).

#### Remove additional metadata when you only need IP and port data
- In security use cases interested only in IP addresses and ports, remove the additional metadata to reduce the data consumed in Cloud Logging. Example workflow: network forensics (determining which IPs talked with whom and when; identifying compromised IP addresses found by analyzing flows).

#### Use Network Intelligence Center to get insights into your networks
A single console for network visibility, monitoring, and troubleshooting. Components are in the table below.

### Reference architectures

#### Single project, single VPC network
- The initial architecture includes all components needed to deploy highly available architectures across multiple regions, with subnet-level isolation and a 99.99% SLA connecting to your on-premises data centers.

#### Single host project, multiple service projects, single Shared VPC
- Builds on the initial architecture: Shared VPC host projects and multiple service projects let administrators delegate administrative responsibilities such as creating and managing instances to Service Project Admins while keeping centralized control over subnets, routes, and firewalls.

#### Multiple host projects, multiple service projects, multiple Shared VPC
- An architecture for VPC isolation building on the high-availability design while separating prod from other projects. Reasons: audit requirements (such as PCI), quota considerations between environments, or another layer of logical isolation. You only require two interconnects (for redundancy) per location but can add multiple Interconnect attachments to multiple VPC networks or regions from those.
- Isolation can introduce the need for replication, as you decide where to place core services such as proxies, authentication, and directory services. A Shared Services VPC network can avoid this replication and share these services with other VPC networks through NCC, while centralizing administration and deployment.

#### Stateful L7 firewall between VPC networks
- Multiple VPC networks bridged by an L7 next-generation firewall (NGFW) appliance acting as a multi-NIC bridge between VPC networks. An untrusted, outside VPC network terminates hybrid interconnects and internet-based connections on the outside leg of the L7 NGFW for inspection. The key principle: filter traffic through the firewall before it reaches trusted VPC networks.
- Each VPC network must reside in the project where you insert the VM-based NGFW; because quotas are enforced at the project level, consider the aggregate of all VPC resources.

#### Multiple VPC networks interconnected with NCC
- Multiple VPC networks connect to each other using NCC. A transit VPC network terminates hybrid interconnects and shares hybrid connectivity across all other VPCs, avoiding VLAN attachments for each VPC network and consolidating external connectivity and routing considerations. One or more shared services VPC networks can host common services such as proxies, authentication, and directory services. The key principle: handle the different services and connection types as spokes to an NCC hub that provides any-to-any connectivity among them. Described in detail in "Cross-Cloud Network inter-VPC connectivity using Network Connectivity Center" (https://docs.cloud.google.com/architecture/ccn-distributed-apps-design/ccn-ncc-vpn-ra).

## Options / Props

### Network Intelligence Center components

| Component | Use |
|---|---|
| Network Topology | Visualize your network topology |
| Connectivity Tests | Help diagnose connectivity issues with your VPC networks |
| Performance Dashboard | Check the performance of the physical networking underlying your VPC virtual networks |
| Firewall Insights | Understand your firewall rules and how they interact |
| Network Analyzer | Monitor VPC network configurations and detect misconfigurations and suboptimal configurations |
| Flow Analyzer | Better understand VPC traffic flows |

### VPC Flow Logs tuning by use case

| Use case | Tuning recommended |
|---|---|
| Network monitoring (long-lived connections) | Increase the log aggregation interval to 15 minutes |
| Network usage and traffic expense | Use sampling to reduce volume |
| Network forensics / security (IP and port only) | Remove additional metadata |

### Reference architecture summary

| Architecture | Key points |
|---|---|
| Single project, single VPC network | Multi-region HA, subnet-level isolation, 99.99% SLA to on-premises |
| Single host project, multiple service projects, single Shared VPC | Delegate instance administration; centralized subnets, routes, firewalls |
| Multiple host projects, multiple service projects, multiple Shared VPC | VPC isolation (audit such as PCI, quotas, logical isolation); two interconnects per location for redundancy; optional Shared Services VPC via NCC |
| Stateful L7 firewall between VPC networks | Multi-NIC NGFW bridge, untrusted outside VPC, aggregate project quotas |
| Multiple VPC networks interconnected with NCC | Transit VPC for hybrid, shared services VPCs, NCC hub any-to-any |

## Notes

- The Network Intelligence Center components, VPC Flow Logs tuning and reference architecture summary tables in Options / Props summarize the source's prose; the source has no such tables.
- Cloud Logging, VPC Flow Logs, and Network Intelligence Center product setup belongs to `gcp-observability` and `gcp-networking`. Cross-Cloud Network design is a separate category of this skill.
- Source: https://docs.cloud.google.com/architecture/best-practices-vpc-design (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: the source says "a 99.99% SLA connecting to your on-premises data centers"; the Cloud Interconnect documentation (https://docs.cloud.google.com/network-connectivity/docs/interconnect/concepts/dedicated-overview, retrieved 2026-11-30) states that a 99.99% availability level requires a critical production topology of at least four connections, two in one metro and two in another, with the connections in the same metro in different edge availability domains, and that two connections in the same metro give 99.9%. An implementer must not assume the SLA from the reference architecture alone and must build the redundant topology that the SLA requires. Cloud Interconnect is covered by gcp-networking.

## Related

- [best-practices-vpc-design-foundations.md](./best-practices-vpc-design-foundations.md)
- [best-practices-vpc-design-connectivity.md](./best-practices-vpc-design-connectivity.md)
- [best-practices-vpc-design-security-services.md](./best-practices-vpc-design-security-services.md)
