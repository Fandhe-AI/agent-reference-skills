---
source: https://docs.cloud.google.com/vmware-engine/docs/concepts-vmware-components
---

# Private cloud VMware components

A private cloud is an isolated VMware stack (ESXi hosts, vCenter, vSAN, NSX) managed by a vCenter Server in a management domain. VMware Engine deploys ESXi (hypervisor on dedicated nodes), vCenter (central management), vSAN (hyper-converged software-defined storage), NSX Data Center (network virtualization and security) and HCX (application migration and workload rebalancing across data centers and clouds). Generated sign-in credentials for these components are available from the private cloud details page.

## Signature / Usage

### Retrieve NSX sign-in credentials

```bash
gcloud vmware private-clouds nsx credentials describe \
    --private-cloud=my-private-cloud --location=us-west2-a \
    --project=my-project
```

### ESXi and vCenter

- Each node has four physical network interfaces connected to the underlying network. VMware Engine creates a vSphere distributed switch (VDS) on vCenter using them as uplinks, configured in active mode for high availability.
- vCenter Server Appliance (VCSA) provides authentication, management and orchestration. Each private cloud has its own VCSA with an embedded Platform Services Controller (PSC); adding nodes to a private cloud adds them to the VCSA.
- vCenter Single Sign-On domain name is `gve.local`. The default user `CloudOwner@gve.local` is created for vCenter access. On-premises / Active Directory identity sources can be added.

### vSAN

- Clusters have fully configured all-flash vSAN storage (local SSDs). At least three nodes of the same node type are required to create a vSphere cluster with a vSAN datastore.
- By default compression only is enabled on the vSAN datastore of a new cluster; you can select no space efficiency per datastore. Disabling compression requires a vSAN resync, which can take a long time when large amounts of data are stored.
- vSAN Enterprise data encryption for data at rest and in transit is available.
- To comply with the SLA, VMware Engine requires 20% slack space available on vSAN; maintain 20% spare capacity on the vSAN datastore.
- Each vSphere cluster has a default vSAN storage policy applied to its datastore. A policy defines Failures to tolerate (FTT) and the failure tolerance method.

### NSX Data Center features supported by VMware Engine

- Switching, DNS, DHCP, IPAM: optimized ARP learning and broadcast suppression, unicast and head-end replication, SpoofGuard, IP blocks / subnets / pools, IPv4 DHCP server / relay / static bindings, IPv4 DNS relay / proxy.
- Routing: null routes, static routing, device routing, BGP route controls using route maps and prefix lists.
- NAT: NAT on North/South and East/West logical routers, source NAT, destination NAT, N:N NAT.
- Firewall: Edge and Distributed Firewall, common firewall UI, firewall sections and logging, stateful Layer 2 and Layer 3 rules, tag-based rules, distributed firewall-based IPFIX; policies, tags and groups (object tagging, network-, workload-, IP- and MAC-based grouping).
- VPN: Layer 2 VPN, Layer 3 VPN (IPv4).
- Integrations: container networking and security using Tanzu Kubernetes Grid (TKG) only; VMware Cloud Director service; VMware Aria Automation; VMware Aria Operations for Logs.
- Authentication and authorization: direct Active Directory integration using LDAP, OpenLDAP, RBAC.
- Automation: REST API, Java SDK, Python SDK, Terraform provider, Ansible modules, OpenAPI/Swagger specifications.
- Inspection: port mirroring, Traceflow, switch-based IPFIX.

### Updates and upgrades responsibility

- HCX: VMware Engine handles initial installation, configuration and monitoring. You are responsible for lifecycle management of HCX Cloud and service appliances such as HCX-IX Interconnect. Upgrade HCX Manager and deployed service appliances from the HCX Cloud interface; check end of support dates in the VMware Product Lifecycle Matrix.
- ESXi, vCenter, PSC, NSX: Google is responsible for lifecycle management. Patches are security patches or bug fixes; updates are minor version changes; upgrades are major version changes.
- Google aims to commence rollouts of relevant critical patches within one week of their availability; completion varies with scheduling and the need to avoid downtime. Quarterly maintenance updates are provided; for a new major version, Google coordinates a maintenance window with customers.

### vSphere cluster

- The first cluster hosts the vSphere management components in a management resource pool and can't be deleted to shrink the private cloud. vSphere HA provides VM high availability; the relationship between nodes and FTT is `Number of nodes = 2N+1`, where `N` is the FTT. For production workloads use at least 3 nodes.
- A single-node private cloud (no time limit) can be resized to three or more nodes, which starts vSAN data replication; it needs at least three nodes and completed replication for SLA coverage. DRS and HA don't work on one node.
- VMware infrastructure maintenance can occur every 1-2 months (frequency expected to decline) and usually doesn't interrupt the VMware management plane and applications, vCenter access, all networking and storage, or all cloud traffic.
- You can install a VM with any guest operating system supported by VMware for the ESXi version in your private cloud (VMware Compatibility Guide for Guest OS).
- External storage can scale storage independently of compute; contact Google Support or your sales representative.
- Licensing: bring your own VCF licenses. New capacity already requires BYOL except under CUDs for new nodes purchased on or before October 15, 2025, and license-included on-demand usage ends on June 30, 2027. Committed use discount (CUD) types that include licenses are generally no longer sold; existing ones run to the end of their term. See [vcf-license-management.md](../vmware-engine-private-clouds/vcf-license-management.md).

## Options / Props

### VMware component versions

| Component | Version | Licensed version |
| --- | --- | --- |
| ESXi | 8.0 Update 3f | VMware Cloud Foundation |
| vCenter | 8.0 Update 3e | VMware Cloud Foundation |
| vSAN | 8.0 Update 3 | VMware Cloud Foundation |
| NSX Data Center | 4.2.2.1 | VMware Cloud Foundation |
| HCX | 4.10.3 | VMware Cloud Foundation |
| Aria | 8.16 | VMware Cloud Foundation |

VMware Engine deploys a version of HCX made available to Google Cloud by VMware. Update HCX after private cloud creation to retrieve the latest version for your environment.

### Default vSAN storage policy

| FTT | Failure tolerance method | Number of nodes in vSphere cluster |
| --- | --- | --- |
| 1 | RAID 1 (mirroring) Creates 2 copies | 3 and 4 nodes |
| 2 | RAID 1 (mirroring) Creates 3 copies | 5 to 32 nodes |

### Supported vSAN storage policies

| FTT | Failure tolerance method | Minimum number of nodes required in vSphere cluster |
| --- | --- | --- |
| 1 | RAID 1 (mirroring) | 3 |
| 1 | RAID 5 (erasure coding) | 4 |
| 2 | RAID 1 (mirroring) | 5 |
| 2 | RAID 6 (erasure coding) | 6 |
| 3 | RAID 1 (mirroring) | 7 |

### vSphere cluster limits, standard private clouds that meet SLA requirements

| Resource | Limit |
| --- | --- |
| Minimum number of nodes to create a private cloud (first cluster) | 3 |
| Minimum number of nodes to create a cluster | 3 |
| Maximum number of nodes per cluster | 32 |
| Maximum number of nodes per private cloud | 128 |
| Maximum number of clusters per private cloud | 21 |

### vSphere cluster limits, stretched private clouds

| Resource | Limit |
| --- | --- |
| Minimum number of nodes to create a stretched private cloud (first cluster) | 6 |
| Minimum number of nodes to create a stretched cluster | 6 |
| Maximum number of nodes per stretched cluster | 30 |
| Maximum number of nodes per stretched private cloud | 128 |
| Maximum number of clusters per stretched private cloud | 16 |

### NSX features with restrictions

Customers who created their Google Cloud account on or before August 30, 2022 can request access to these features through Cloud Customer Care; for later accounts they are unsupported.

| Feature | Use case | Recommended alternative | On or before August 30, 2022 | After August 30, 2022 |
| --- | --- | --- | --- | --- |
| Layer 3 multicast | Multi-hop Layer 3 multicast routing | Layer 2 multicast is supported within an NSX subnet, so all multicast traffic reaches workloads on the same NSX subnet. | Supported | Unsupported |
| Quality of Service (QoS) | VoIP and latency-sensitive applications where network oversubscription occurs | None required: the network is not oversubscribed, and QoS tags exiting a private cloud are stripped when entering the VPC through a peering connection. | Supported | Unsupported |
| SNMP traps | Legacy alerting protocol | Events and alarms can be configured within NSX using modern protocols. | Supported | Unsupported |
| NAT features such as stateless NAT, NAT logging, NAT64 | Carrier-grade NAT in large telecommunication deployments | NSX supports source/destination NAT and N:N NAT on North/South and East/West logical routers. | Supported | Unsupported |
| Intent-based networking and security policies | Used with VMware Aria to create business-based firewall policies in NSX | Use NSX Gateway and Distributed Firewall features. | Supported | Unsupported |
| Identity-based groups using Active Directory | VDI deployments that detect the logged-in user and apply custom NSX firewall rules | Assign users to workstations with the dedicated-assignment pool and apply firewall rules by pool using NSX tags. | Supported | Unsupported |
| Layer 7 attribute (App ID) rules | NSX firewall rules | Use NSX Service Groups to define ports and services. | Supported | Unsupported |
| Stateless Layer 2 and Layer 3 firewall rules | Carrier-grade high-speed firewalls in large telecommunication deployments | NSX supports stateful high-performance Layer 2 and Layer 3 rules. | Supported | Unsupported |
| NSX service insertion | Automate North/South or East/West deployment of third-party network services | For third-party security vendors a routed model is recommended over service insertion so routine service upgrades don't affect network availability. | Contact Cloud Customer Care | Unsupported |

## Notes

- The licensing line follows the VCF license management guide and the CUD page; on 2026-12-24 this page's source still said you can choose a CUD type "that includes licenses".
- Source: https://docs.cloud.google.com/vmware-engine/docs/vcf-license-management (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/vmware-engine/docs/service-announcements (October 31, 2025 and November 24, 2026 entries; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/vmware-engine/docs/cud (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/vmware-engine/docs/concepts-vmware-components (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/vmware/private-clouds/nsx/credentials/describe (gcloud 593.0.0 help)
- Source inconsistency: this page's source gives 21 as the maximum number of clusters per standard private cloud; the private cloud concepts page (`overview.md`) gives 32.
- Source inconsistency: this page's source says "VMware Engine permits single-node private clouds without a time limit"; the single node private cloud page (https://docs.cloud.google.com/vmware-engine/docs/private-clouds/howto-create-single-node-private-cloud) says "To create a single node private cloud, which expires after 60 days", and the Discovery document (`vmwareengine` v1, `PrivateCloud.type` = `TIME_LIMITED`) describes a "Time limited private cloud" that "Will be deleted after defined period of time".
- The version table has a footnote marker `^1^` on the HCX sentence with no matching marker in the table rows in the source; it is kept as written.
- Credentials printed by the command are secrets: don't paste them into tickets or shell history.
- Distance: HCX migration features are in `migration-options.md`; Google Cloud IAM and vCenter roles are in `permission-model.md`.

## Related

- [overview.md](./overview.md)
- [permission-model.md](./permission-model.md)
- [maintenance-updates.md](./maintenance-updates.md)
- [migration-options.md](./migration-options.md)
