---
source: https://docs.cloud.google.com/architecture/network-architecture
---

# Designing networks for migrating enterprise workloads: Architectural approaches (patterns, hierarchy, VPC design)

Introduces a series on networking and security architectures for enterprises migrating data center workloads to Google Cloud, emphasizing advanced connectivity, zero-trust security principles and manageability across a hybrid environment. This page covers the three architectural patterns, the resource hierarchy and administrative controls, and VPC design considerations. The building blocks are on the companion page.

## Signature / Usage

### Audience and series

- For systems architects, network administrators and security administrators planning to migrate on-premises workloads. Assumes familiarity with data center networking and security concepts, existing workloads (with some planned for migration), and the concepts in "Architectures for Protecting Cloud Data Planes" (https://research.google/pubs/pub51077/), which classifies architectures into lift-and-shift, hybrid services and zero-trust distributed.
- Use these security guidances together with guidance on reliability, availability, scale, performance and governance.
- Series: this document; Networking for secure intra-cloud access (https://docs.cloud.google.com/architecture/network-secure-intra-cloud-access); Networking for internet-facing application delivery (https://docs.cloud.google.com/architecture/network-application-delivery); Networking for hybrid and multi-cloud workloads (https://docs.cloud.google.com/architecture/network-hybrid-multicloud).
- VMs are used as examples; the information applies to other resources that use VPC networks, like Cloud SQL instances and GKE nodes.

### Overview of architectural patterns

Cloud networking constructs are software-defined; application owners have limited control of the underlying stack and need a model with a secure perimeter and workload isolation. The patterns build on one another and form a spectrum rather than a strict choice.

#### Lift-and-shift pattern

- Workloads migrate without refactoring. Network and security engineers use Layer 3 and Layer 4 controls through network virtual appliances that mimic on-premises physical devices and cloud firewall rules in the VPC network. Workload owners deploy services in VPC networks.
#### Hybrid services pattern

- Lift-and-shift workloads may need cloud services such as BigQuery or Cloud SQL, typically at Layer 4 and Layer 7, so isolation and security cannot be done strictly at Layer 3. Service networking and VPC Service Controls provide connectivity and security based on the identities of the accessed and requesting services; rich access-control policies are possible.
#### Zero-trust distributed pattern

- Security enforcement extends beyond perimeter controls. Inside the perimeter workloads communicate only if their IAM identity has specific permission, denied by default. Trust is identity-based and enforced per application; workloads are microservices with centrally issued identities that validate callers and make policy-based per-request decisions, often implemented with distributed proxies (a service mesh) instead of centralized gateways. User and device access to enterprise applications can be zero-trust enforced with Identity-Aware Proxy (IAP), with identity- and context-based controls for internet or intranet traffic.
#### Combining patterns

- Enterprises usually use a combination of all three. The cloud data plane controls plus administrative controls form the foundation of an end-to-end security perimeter.

### Resource hierarchy and administrative controls

- The organization resource is the root node; it can have folders and projects as children; a folder has projects or other folders; all other resources are children of projects. Folders group projects; projects form the basis for creating, enabling and using all services (manage APIs, enable billing, collaborators, permissions).
- IAM roles, access policies and permissions can be assigned at all hierarchy levels. "IAM policies are inherited by resources lower in the hierarchy. These policies can't be altered by resource owners who are lower in the hierarchy." In some cases IAM is more granular (for example objects in a namespace or cluster in GKE).

### Design considerations for Google Virtual Private Cloud networks

- A VPC network is a virtual version of a traditional physical network, a completely isolated, private network partition. By default workloads in one VPC network cannot communicate with another, so VPC networks form a security boundary. Each has its own private IP address space, so the same IP address can be used in multiple VPC networks without conflict; ranges can be reused as long as the networks aren't connected or peered.
- VPC networks are global: resources in a project's VPC network communicate directly over Google's private backbone; a network can have subnetworks in different regions spanning multiple zones, and VMs in any region communicate privately via local VPC routes.
#### Sharing a network using Shared VPC

- Shared VPC lets an organization connect multiple projects to a common VPC network so they communicate securely using internal IPs; network administrators of the shared network apply and enforce centralized control. Designate a host project and attach service projects; the host project's VPC networks are Shared VPC networks, and eligible resources from service projects use their subnets. Typical use: network and security administrators centralize management of subnets and routes while application and development teams create and delete VMs and deploy workloads in designated subnets.

#### Isolating environments by using VPC networks

- Reasons: default-deny communication between VPC networks that represent an organizationally meaningful distinction; overlapping IP ranges (pre-existing on-premises environments, acquisitions, other clouds); delegating full administrative control of a network to a part of the enterprise.
- Disadvantage: multiple VPC networks can increase the administrative overhead of managing services that span networks.
- Common patterns: isolate development, staging and production environments (VPC networks as security boundaries; developers have a high degree of access to development networks; changes move to staging for integrated testing, then production); isolate business units (a VPC network per business unit with control delegated to its administrators; services that span the enterprise or user-facing multi-unit applications are exposed using techniques described later).
- Recommendation: "design your VPC networks to have the broadest domain that aligns with the administrative and security boundaries of your enterprise." Additional isolation between workloads in the same VPC network can use security controls such as firewalls. See "Best practices and reference architectures for VPC design" (https://docs.cloud.google.com/architecture/best-practices-vpc-design) and "Networking" in the Google Cloud enterprise foundations blueprint (https://docs.cloud.google.com/architecture/blueprints/security-foundations/networking).

### Reference architectures

The series documents present reference architectures for intra-cloud, internet-facing and hybrid workloads, built on the cloud data plane realized with these building blocks and patterns. They are not exhaustive but cover the most common scenarios; real-world services might combine designs.

## Options / Props

| Pattern | Controls named in the source |
|---|---|
| Lift-and-shift | Layer 3 and Layer 4 controls: network virtual appliances and cloud firewall rules in the VPC network |
| Hybrid services | Service networking and VPC Service Controls, based on the identities of the service being accessed and the service requesting access |
| Zero-trust distributed | IAM identity with specific permission (denied by default); identity-based trust enforced for each application; distributed proxies (a service mesh); IAP for users and devices |

| VPC isolation pattern | Description |
|---|---|
| Development, staging, production | Complete segregation with progressive rollout between environments |
| Business units | A VPC network per unit with delegated administration; useful for acquired or autonomous units |

## Notes

- The tables in Options / Props summarize the source's prose; the source has no such tables.
- Product setup belongs to `gcp-networking` (VPC, Shared VPC), `gcp-foundation` (hierarchy, IAM) and `gcp-security` (VPC Service Controls, IAP); landing zone network design is covered in the vpc-network-design category of this skill.
- Source: https://docs.cloud.google.com/architecture/network-architecture (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [network-architecture-building-blocks.md](./network-architecture-building-blocks.md)
- [network-secure-intra-cloud-access.md](./network-secure-intra-cloud-access.md)
- [network-application-delivery.md](./network-application-delivery.md)
- [network-hybrid-multicloud.md](./network-hybrid-multicloud.md)
