---
source: https://docs.cloud.google.com/architecture/ccn-distributed-apps-design/connectivity
---

# Cross-Cloud Network connectivity: segmentation and project structure

First part of the "Network segmentation and connectivity for distributed applications in Cross-Cloud Network" guide: the phases in which you choose the network segmentation and project structure and the workload placement. The remaining choices (external and hybrid connectivity, internal VPC connectivity, DNS) are in the sibling pages.

## Signature / Usage

### Choices made across the guide

- The overall network segmentation and project structure.
- Where you place your workload.
- How projects are connected to external on-premises and other cloud provider networks (connectivity, routing, encryption).
- How your VPC networks are connected internally to each other.
- How Google Cloud VPC subnets are connected to each other and to other networks, including service reachability and DNS.

### Network segmentation and project structure

During planning you "must decide" between two project structures:

- **Consolidated infrastructure host project**: a single infrastructure host project manages all networking resources for all applications.
- **Segmented host projects**: an infrastructure host project combined with a different host project for each application.

Also during planning:

- "We recommend" deciding the administrative domains for your workload environments.
- Scope permissions for infrastructure administrators and developers on the principle of least privilege, and scope application resources into different application projects.
- Infrastructure administrators set up connectivity to share resources, so shared infrastructure resources can be handled in an infrastructure project; development and production teams can manage workloads in separate projects and use the infrastructure project's resources to create and manage resources, services, load balancing and DNS routing policies.
- Decide how many VPC networks to implement initially and how they are organized in the resource hierarchy. See "Decide a resource hierarchy for your Google Cloud landing zone" and "Deciding whether to create multiple VPC networks" (https://docs.cloud.google.com/architecture/landing-zones/decide-resource-hierarchy, https://docs.cloud.google.com/architecture/best-practices-vpc-design#decide-whether-to-create-multiple-vpcs).

Recommended VPCs for Cross-Cloud Network:

- One or more application VPCs to host the resources for the different applications.
- One or more transit VPCs, where all external connectivity is handled.
- One or more services-access VPCs, which can be used to consolidate the deployment of private access to published services.

This VPC structure can be used with either project structure.

### Consolidated infrastructure host project

- One infrastructure host project manages all networking resources: VPC networks and subnets, Network Connectivity Center hubs, VPC Network Peering, and load balancers.
- Multiple application Shared VPCs with their application service projects can be created in the infrastructure host project to match the organization structure; use multiple application service projects to delegate resource administration.
- All networking across all application VPCs is billed to the consolidated infrastructure host project.
- Many application service projects can share a smaller number of application VPCs.

### Segmented host projects

- Each group of applications has its own application host project and VPC networks; multiple application service projects can be attached to a host project.
- Billing for network services is split: infrastructure charges go to the infrastructure host project; network charges, such as data transfer for applications, go to each application host project.

### Workload placement

- Many connectivity choices depend on the regional locations of your workloads.
- "You should decide where your workloads will be before choosing connectivity locations." See Best practices for Compute Engine regions selection (https://docs.cloud.google.com/solutions/best-practices-compute-engine-region-selection).

## Options / Props

| Project structure | Network resources managed in | Billing |
|---|---|---|
| Consolidated infrastructure host project | One infrastructure host project, with multiple application Shared VPCs and service projects inside it | All networking across all application VPCs billed to the consolidated infrastructure host project |
| Segmented host projects | Infrastructure host project plus one application host project (with its VPC networks) per application group | Infrastructure charges to the infrastructure host project; application network charges (such as data transfer) to each application host project |

## Notes

- The table in Options / Props summarizes the source's prose; the source has no such table.
- Source: https://docs.cloud.google.com/architecture/ccn-distributed-apps-design/connectivity (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Resource hierarchy, Shared VPC and organization policy product setup belongs to `gcp-foundation` and `gcp-networking`.

## Related

- [ccn-distributed-apps-design.md](./ccn-distributed-apps-design.md)
- [connectivity-external-hybrid.md](./connectivity-external-hybrid.md)
- [connectivity-internal-dns.md](./connectivity-internal-dns.md)
