---
source: https://docs.cloud.google.com/architecture/blueprints/security-foundations/networking
---

# Enterprise Foundations Blueprint: Networking Topology, Project Deployment Patterns, IP Allocation

The blueprint's structure for VPC networks and IP address space: the two network topologies, how workload projects connect to the network, and the IP ranges allocated per purpose, region, and environment. DNS, firewall policies, private API access, internet and hybrid connectivity are in [networking-dns-firewall-connectivity.md](./networking-dns-firewall-connectivity.md).

## Signature / Usage

### Network topology

The blueprint repository provides two options:

- Separate Shared VPC networks for each environment, with no network traffic directly allowed between environments.
- A hub-and-spoke model that adds a hub network to connect each environment in Google Cloud, with traffic between environments gated by a network virtual appliance (NVA).

Choose the Shared VPC network for each environment topology "when you don't want direct network connectivity between environments". Choose hub-and-spoke "when you want to allow network connectivity between environments that is filtered by an NVA, such as when you rely on existing tools that require a direct network path to every server in your environment."

Both use Shared VPC as the principal networking construct because it allows a clear separation of responsibilities: network administrators manage network resources in a centralized host project, and workload teams deploy their own application resources and consume the network in service projects attached to the host project.

### Shared VPC network for each environment topology

- Recommended "If you require network isolation between your development, non-production, and production networks on Google Cloud"; it allows no network traffic between environments.
- Each environment (production, non-production, development) has one Shared VPC network (the same pattern repeated).
- Each Shared VPC network has two subnets, each in a different region.
- On-premises connectivity: four VLAN attachments to the Dedicated Interconnect instance for each Shared VPC network, using four Cloud Router services (two in each region for redundancy).
- If traffic must flow directly between environments, you must take additional steps: for example configure Private Service Connect endpoints to expose a service from one VPC network to another, or configure your on-premises network to let traffic flow from one Google Cloud environment to on-premises and then to another Google Cloud environment.

### Hub-and-spoke network topology

- Recommended "If you deploy resources in Google Cloud that require a direct network path to resources in multiple environments".
- Adds a hub network; the development, non-production, and production networks (spokes) connect to the hub through VPC Network Peering. If you anticipate exceeding the quota limit, you can use an HA VPN gateway instead.
- Connectivity to on-premises networks is allowed only through the hub network; all spokes can communicate with shared resources in the hub and use this path to reach on-premises.
- The hub includes an NVA for each region, deployed redundantly behind internal Network Load Balancer instances; the NVA is the gateway that allows or denies traffic between spoke networks.
- The hub also hosts tooling that requires connectivity to all other networks (for example, configuration management tools on VM instances in the common environment).
- Routes are exchanged hub-to-spoke through custom routes exchange. Connectivity between spokes must be routed through the NVA because "VPC Network Peering is non-transitive"; you must configure the virtual appliances to selectively allow traffic between spokes.

### IP address allocation

You might need to change the ranges based on IP address availability in your existing hybrid environment. Allocation concepts:

- Subdivided into ranges for each combination of purpose, region, and environment.
- Some resources are global and don't need per-region subdivisions.
- By default, regional resources deploy in two regions; unused ranges let you expand into six additional regions.
- The hub network is only used in hub-and-spoke; development, non-production, and production are used in both topologies.

### How each IP range type is used

- **Primary subnet ranges**: resources deployed to the VPC network, such as VM instances, use internal IP addresses from these ranges.
- **Private services access**: some services such as Cloud SQL require a preallocated subnet range. The blueprint reserves a /21 range globally for each Shared VPC network; when you create a service depending on private services access, you allocate a regional /24 subnet from the reserved /21.
- **Private Service Connect**: each VPC network is provisioned with a Private Service Connect endpoint to reach Google Cloud APIs without relying on outbound internet traffic or publicly advertised internet ranges.
- **Proxy-based load balancers**: some Application Load Balancers require preallocated proxy-only subnets. The blueprint doesn't deploy Application Load Balancers that require this range, but allocating in advance reduces friction when workloads need a new subnet range.
- **Secondary subnet ranges**: some use cases, such as container-based workloads, require secondary ranges. The blueprint doesn't deploy services needing them, but allocates ranges from the RFC 6598 IP address space. If you struggle to allocate large enough CIDR blocks, consider deploying those services in the floating project pattern.

## Options / Props

### Topology choice

| Topology | Choose when | Inter-environment traffic |
|---|---|---|
| Shared VPC network for each environment | You don't want direct network connectivity between environments; need isolation between development, non-production, and production | None by design |
| Hub-and-spoke | Resources need a direct network path to resources in multiple environments; existing tools require a direct path to every server | Allowed, filtered by an NVA in the hub |

### Project deployment patterns

When creating new projects for workloads, decide how resources connect to the existing network.

| Pattern | Description | Example usage |
|---|---|---|
| Shared VPC service projects | These projects are configured as service projects to a Shared VPC host project. Use this pattern when resources in your project have the following criteria: - Require network connectivity to the on-premises environment or resources in the same Shared VPC topology. | example_shared_vpc_project.tf |
| Floating projects | Floating projects are not connected to other VPC networks in your topology. Use this pattern when resources in your project have the following criteria: - Don't require full mesh connectivity to an on-premises environment or resources in the Shared VPC topology. - Don't require a VPC network, or you want to manage the VPC network for this project independently of your main VPC network topology (such as when you want to use an IP address range that clashes with the ranges already in use). You might have a scenario where you want to keep the VPC network of a floating project separate from the main VPC network topology but also want to expose a limited number of endpoints between networks. In this case, publish services by using Private Service Connect to share network access to an individual endpoint across VPC networks without exposing the entire network. | example_floating_project.tf |
| Peering projects | Peering projects create their own VPC networks and peer to other VPC networks in your topology. Use this pattern when resources in your project have the following criteria: - Require network connectivity in the directly peered VPC network, but don't require transitive connectivity to an on-premises environment or other VPC networks. - Must manage the VPC network for this project independently of your main network topology. If you create peering projects, it's your responsibility to allocate non-conflicting IP address ranges and plan for peering group quota. | example_peering_project.tf |

### IP address space allocated by the blueprint (the hub environment only applies in the hub-and-spoke topology)

| Purpose | Region | Hub environment | Development environment | Non-production environment | Production environment |
|---|---|---|---|---|---|
| Primary subnet ranges | Region 1 | 10.8.0.0/18 | 10.8.64.0/18 | 10.8.128.0/18 | 10.8.192.0/18 |
| Primary subnet ranges | Region 2 | 10.9.0.0/18 | 10.9.64.0/18 | 10.9.128.0/18 | 10.9.192.0/18 |
| Primary subnet ranges | Unallocated | 10.{10-15}.0.0/18 | 10.{10-15}.64.0/18 | 10.{10-15}.128.0/18 | 10.{10-15}.192.0/18 |
| Private services access | Global | 10.16.32.0/21 | 10.16.40.0/21 | 10.16.48.0/21 | 10.16.56.0/21 |
| Private Service Connect endpoints | Global | 10.17.0.5/32 | 10.17.0.6/32 | 10.17.0.7/32 | 10.17.0.8/32 |
| Proxy-only subnets | Region 1 | 10.26.0.0/23 | 10.26.2.0/23 | 10.26.4.0/23 | 10.26.6.0/23 |
| Proxy-only subnets | Region 2 | 10.27.0.0/23 | 10.27.2.0/23 | 10.27.4.0/23 | 10.27.6.0/23 |
| Proxy-only subnets | Unallocated | 10.{28-33}.0.0/23 | 10.{28-33}.2.0/23 | 10.{28-33}.4.0/23 | 10.{28-33}.6.0/23 |
| Secondary subnet ranges | Region 1 | 100.72.0.0/18 | 100.72.64.0/18 | 100.72.128.0/18 | 100.72.192.0/18 |
| Secondary subnet ranges | Region 2 | 100.73.0.0/18 | 100.73.64.0/18 | 100.73.128.0/18 | 100.73.192.0/18 |
| Secondary subnet ranges | Unallocated | 100.{74-79}.0.0/18 | 100.{74-79}.64.0/18 | 100.{74-79}.128.0/18 | 100.{74-79}.192.0/18 |

## Notes

- The topology table in Options / Props summarizes the source's prose; the source has no such table.
- VPC, Shared VPC, Private Service Connect, and Cloud Router setup belongs to the `gcp-networking` skill; the Terraform stages belong to `gcp-iac`.
- Source: https://docs.cloud.google.com/architecture/blueprints/security-foundations/networking (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [networking-dns-firewall-connectivity.md](./networking-dns-firewall-connectivity.md)
- [organization-structure.md](./organization-structure.md)
- [blueprint-summary.md](./blueprint-summary.md)
