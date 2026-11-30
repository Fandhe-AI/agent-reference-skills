---
source: https://docs.cloud.google.com/architecture/best-practices-vpc-design
---

# VPC Design Best Practices: Principles, Addressing, Single VPC and Shared VPC, Multiple VPC Networks

The first part of the best practices and typical enterprise architectures guide for Virtual Private Cloud (VPC) design, for cloud network architects and system architects already familiar with Google Cloud networking concepts. Covers general principles, naming, addresses and subnets, single VPC and Shared VPC, and deciding whether to create multiple VPC networks. Connecting VPC networks, hybrid, security, NAT / DNS, API access, logging, and reference architectures are in [best-practices-vpc-design-connectivity.md](./best-practices-vpc-design-connectivity.md), [best-practices-vpc-design-security-services.md](./best-practices-vpc-design-security-services.md), and [best-practices-vpc-design-visibility-reference.md](./best-practices-vpc-design-visibility-reference.md).

## Signature / Usage

### General principles and first steps

#### Identify decision makers, timelines, and pre-work
- First identify the decision makers, timelines, and pre-work needed to address stakeholder requirements.
- Stakeholders might include application owners, security architects, solution architects, and operations managers; they can change depending on whether you plan for a project, a line of business, or the entire organization.
- Pre-work includes getting the team acquainted with VPC design concepts and terminology (Resource Manager, IAM, and VPC documentation).

#### Consider VPC network design early
- Make VPC network design an early part of designing your organizational setup. "It can be disruptive to your organization if you later need to change fundamental things such as how your network is segmented or where your workloads are located."
- Different VPC configurations have significant implications for routing, scale, and security.

#### Keep it simple
- "Keeping the design of your VPC network topology simple is the best way to ensure a manageable, reliable, and well-understood architecture."

#### Use clear naming conventions
- Make naming simple, intuitive, and consistent so administrators and end users understand each resource's purpose, location, and differentiation. Use commonly accepted abbreviations and familiar terminology.
- Example components: company name `acmeco`; business unit `hr`; application code `comp`; region code `na-ne1` (northamerica-northeast1), `eu-we1` (europe-west1); environment codes `dev`, `test`, `uat`, `stage`, `prod`. Example: `acmeco-hr-comp-eu-we1-dev`.
- Patterns for other resources are in the naming table below. For a subnet containing resources in one zone only, you can use "zone-label" instead of "region-label".

### Addresses and subnets

#### Use custom mode VPC networks
Auto mode networks can be useful for early exploration, but custom mode VPC networks are better suited for most production environments. "We recommend that enterprises use VPC networks in custom mode from the beginning" because:
- Custom mode integrates better into existing IP address management schemes. All auto mode networks use the same set of internal IP ranges, so they might overlap when connected with on-premises corporate networks.
- You can't connect two auto mode VPC networks with VPC Network Peering because their subnets use identical primary IP ranges.
- Auto mode subnets all have the same name as the network; custom mode lets you choose unique, descriptive names.
- When a new region is introduced, auto mode networks automatically get a new subnet there; custom mode networks only get new subnets if you specify them, which can matter for sovereignty and IP address management.
- If the `default` network has no resources, you can delete it. You cannot delete a VPC network until you have removed all resources, including VM instances, that depend on it.

#### Group applications into fewer subnets with larger address ranges
- Some enterprise networks are separated into many small ranges (to identify or isolate an application, or keep a small broadcast domain). "We recommend that you group applications of the same type into fewer, more manageable subnets with larger address ranges in the regions you want to operate."
- Google Cloud uses a software-defined networking (SDN) approach with a full mesh of reachability between all VMs in the global VPC network; "The number of subnets does not affect routing behaviour."
- You can use service accounts or network tags to apply specific routing policies or firewall rules; identity is not based solely on the subnet IP address.
- Some VPC features, including Cloud NAT, Private Google Access, VPC Flow Logs, and alias IP ranges, are configured per subnet. If you need more fine-grained control of these, use additional subnets.

### Single VPC network and Shared VPC

#### Start with a single VPC network for resources that have common requirements
- For many simple use cases a single VPC network provides the features you need and is easier to create, maintain, and understand. Grouping resources with common requirements into a single VPC network establishes the VPC network border as the perimeter for potential issues.
- Factors that might lead to additional VPC networks: scale, network security, financial considerations, operational requirements, and IAM.

#### Use Shared VPC for administration of multiple working groups
- For organizations with multiple teams, Shared VPC extends the simplicity of a single VPC network across multiple working groups. The simplest approach is a single Shared VPC host project with a single Shared VPC network and team service projects attached to the host project network.
- Network policy and control for all networking resources are centralized; service project departments configure and manage non-network resources, giving a clear separation of responsibilities. Resources communicate across project boundaries using internal IP addresses, and shared resources (subnets, routes, firewalls) are managed from the central host project for consistent network policies.

#### Grant the network user role at the subnet level
- The Shared VPC administrator can grant the `networkUser` role at a subnet level (fine-grained service-project authorization) or for all subnets at the host project level.
- "Following the principle of least privilege, we recommend granting the network user role at the subnet level to the associated user, service account, or group." Because subnets are regional, this lets you specify which regions each service project can use.
- You can deploy multiple Shared VPC host projects in an organization, each with one or multiple Shared VPC networks, so different environments can enforce different policy concerns.

#### Use a single host project if resources require multiple network interfaces
- If a service project must deploy resources to multiple isolated VPC networks (for example VM instances with multiple network interfaces), the host project must contain all of the VPC networks providing the services, because a service project can attach to only one host project.

#### Use multiple host projects if resource requirements exceed the quota of a single project
- If the aggregate resource requirements of all VPC networks can't be met within a project's quota, use multiple host projects with a single Shared VPC network per host project, rather than a single host project with multiple Shared VPC networks. Evaluate scale requirements: a single host project requires multiple VPC networks in it, and quotas are enforced at the project level.

#### Use multiple host projects if you need separate administration policies for each VPC network
- Because each project has its own quota, use a separate Shared VPC host project for every VPC network to scale aggregate resources. This allows separate IAM permissions per network because IAM permissions are implemented at project level. For example, if two VPC networks (A and B) are in the same host project, the `networkAdmin` role applies to both.

### Deciding whether to create multiple VPC networks

#### Create a single VPC network per project to map VPC resource quotas to projects
- Quotas are constraints applied at the project or network level; for most resources you can request additional quota. "We recommend creating a single VPC network per project if you expect to grow beyond the default VPC resource quotas", which makes it easier to map project-level quota increases to each VPC network.
- Limits protect system resources in aggregate and generally can't be raised easily, although Google Cloud support and sales teams can work with you to increase some limits. If your VPC network needs to scale beyond limits, discuss with Google Cloud sales and support; you may need multiple VPC networks to meet scaling requirements.

#### Create a VPC network for each autonomous team, with shared services in a common VPC network
- For large enterprises with autonomous teams needing full control of their VPC networks: create a VPC network for each business unit, with shared services (for example analytic tools, CI/CD pipeline and build machines, DNS / directory services) in a common VPC network.

#### Create VPC networks in different projects for independent IAM controls
- A VPC network is a project-level resource with project-level IAM controls, including `networkAdmin`, `securityAdmin`, `networkUser`, and `networkViewer`. By default each IAM role applies to all VPC networks in the project.
- For independent IAM controls per VPC network, create them in different projects. For IAM roles scoped to specific Compute Engine resources such as VM instances, disks, and images, use IAM policies for Compute Engine resources.

#### Isolate sensitive data in its own VPC network
- For compliance initiatives or sensitive or highly regulated data bound by standards such as HIPAA or PCI-DSS, isolating each such environment into its own VPC network can improve security and make it easier to prove compliance.

## Options / Props

### Naming patterns for other networking resources

| Resource | Syntax | Example |
|---|---|---|
| VPC network | `{company name}-{description(App or BU)-label}-{environment-label}-{seq#}` | `acmeco-hr-dev-vpc-1` |
| Subnet | `{company-name}-{description(App or BU)-label}-{region-label}-{environment-label}-{subnet-label}` | `acmeco-hr-na-ne1-dev-vpc-1-subnet-1` |
| Firewall rule | `{company-name}-{description(App or BU)-label}{source-label}-{dest-label}-{protocol}-{port}-{action}` | `acmeco-hr-internet-internal-tcp-80-allow-rule` |
| IP route | `{priority}-{VPC-label}-{tag}-{next hop}` | `1000-acmeco-hr-dev-vpc-1-int-gw` |

### Auto mode vs custom mode (as argued by the source)

| Aspect | Auto mode | Custom mode |
|---|---|---|
| Internal IP ranges | Same set in every auto mode network; may overlap with on-premises | Fits existing IP address management |
| VPC Network Peering | Two auto mode networks can't be peered (identical primary ranges) | Not stated in the source |
| Subnet names | Same as the network | Unique, descriptive names |
| New regions | New subnet added automatically | New subnets only if you specify them |

### Shared VPC host project layout

| Situation | Recommended layout |
|---|---|
| Teams share one set of network policies | Single host project, single Shared VPC network, service projects attached |
| Service project needs resources in several isolated VPC networks (multi-NIC) | Single host project containing all those VPC networks |
| Aggregate resource needs exceed one project's quota | Multiple host projects, one Shared VPC network per host project |
| Separate IAM / administration per VPC network | A separate host project for every VPC network |

## Notes

- The auto mode vs custom mode and Shared VPC host project layout tables, and the naming patterns table, summarize the source's prose and lists; the source has no such tables.
- VPC, Shared VPC, and firewall product setup belongs to the `gcp-networking` skill; resource hierarchy and IAM to `gcp-foundation`.
- Source: https://docs.cloud.google.com/architecture/best-practices-vpc-design (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [best-practices-vpc-design-connectivity.md](./best-practices-vpc-design-connectivity.md)
- [best-practices-vpc-design-security-services.md](./best-practices-vpc-design-security-services.md)
- [best-practices-vpc-design-visibility-reference.md](./best-practices-vpc-design-visibility-reference.md)
