---
source: https://docs.cloud.google.com/architecture/ccn-distributed-apps-design/security
---

# Network security for distributed applications in Cross-Cloud Network

Network security layer of the Cross-Cloud Network design guide: workload security with Google Cloud firewall policies, and perimeter security with third-party network virtual appliances (NVAs) in single-NIC or multi-NIC mode in the transit VPC.

## Signature / Usage

### Security surfaces

- **Workload security**: controls communication between workloads across and within the VPC, using enforcement points close to the workloads. "Whenever possible, Cross-Cloud Network provides workload security by using Cloud Next Generation Firewall."
- **Domain perimeter security**: required at all network boundaries; the perimeter usually interconnects networks managed by different organizations, so tighter controls are often required. Secure communications across VPCs, across hybrid connections to other cloud providers or on-premises data centers, and to the internet.
- The ability to insert third-party NVAs within Google Cloud is "critical" to address perimeter security requirements across hybrid connections.

### Workload security in cloud

- Use firewall policies to secure workloads: stateful firewall capabilities that are horizontally scalable and applied to each VM instance. Their distributed nature supports network micro-segmentation without negatively impacting workload performance.
- Use **hierarchical firewall policies** to improve manageability and enforce posture compliance: create and enforce a consistent policy across the organization, assign to the organization or individual folders. Rules can delegate evaluation to lower-level policies (global or regional network firewall policies) with a `goto_next` action. "Lower-level rules cannot override a rule from a higher level in the resource hierarchy." Common uses: organization or multi-project bastion host access, permitting centralized probing or health check systems, enforcing a virtual network boundary across an organization or group of projects.
- Use **global and regional network firewall policies** to define rules per VPC network, for all regions of the network (global) or a single region (regional).
- For more granular VM-level control, "we recommend" IAM-governed tags at the organization or project level. They apply firewall rules based on the identity of the workload host instead of its IP address, work across VPC Network Peering, and provide intra-subnet micro-segmentation with policy coverage that applies wherever workloads are deployed, independent of network architecture.
- Cloud Next Generation Firewall also supports Threat Intelligence, FQDN and geolocation filtering in addition to stateful inspection and tags.
- "We recommend that you migrate from VPC firewall rules to firewall policies." A migration tool creates a global network firewall policy and converts existing VPC firewall rules into it.

### Perimeter security in cloud

- In multicloud environments perimeter security is usually implemented at each network (on-premises perimeter firewalls plus separate perimeter firewalls per cloud). Because Cross-Cloud Network is designed to be the hub for all communications, you can unify and centralize perimeter controls and deploy a single set of perimeter firewalls, inserting NVAs flexibly.
- Third-party NVAs are deployed in the transit VPC in the hub project, in single-NIC mode or multi-NIC mode (multiple interfaces across multiple VPCs).
- "For Cross-Cloud Network, we recommend a single-NIC deployment for NVAs", because it lets you:
  - Insert the NVAs with policy-based routes.
  - Avoid creating rigid topologies.
  - Deploy in a variety of inter-VPC topologies.
  - Enable autoscaling for the NVAs.
  - Scale to many VPCs over time without changes to the NVA interface deployment.
- Traffic steering uses selective enforcement of policy-based and static routes in the VPC routing tables. Policy-based routes match both source and destination and are enforced only at specific places in the topology, allowing very specific steering for specific flows.
- NVAs are fronted by an internal TCP/UDP load balancer for redundancy, autoscaling for elastic capacity, and flow symmetry for stateful bi-directional traffic processing.

#### Single-NIC NVA perimeter security

The design combines two patterns: insert NVAs at a VPC Network Peering hub with external hybrid connections, and insert NVAs at an HA VPN VPC hub with external hybrid connections. The transit VPC hosts the Cloud Interconnect VLAN attachments and the single-NIC NVAs; application VPCs connect over VPC Network Peering; a central services VPC connects over HA VPN. HA VPN-connected spokes reach peering-connected spokes through the transit VPC, steered through the NVA firewalls with passthrough load balancing, static routes and policy-based routes:

1. To steer HA VPN traffic to the internal load balancer, apply untagged policy-based routes to the transit VPC, using source and destination CIDR ranges that provide traffic symmetry.
2. To steer incoming traffic to the internal passthrough Network Load Balancer, apply policy-based routes to the Cloud Interconnect connections in the transit VPC (regional routes).
3. So traffic leaving the NVA isn't routed directly back to the NVA, make all NVA interfaces the target of a skip policy-based route; traffic then follows the VPC routing table after NVA processing.
4. To steer traffic to the NVA internal load balancers in the transit VPC, apply static routes to the application VPCs; these can be scoped regionally using network tags.

#### Multi-NIC NVA perimeter security

- In multi-NIC mode the topology is more static because NVAs bridge connectivity between the VPCs where their interfaces reside.
- When interface-based zones are required in a firewall, this design assigns different firewall interfaces to external networks (untrusted) and internal networks (trusted), implemented with trusted and untrusted VPCs. Internal communications can use the single-NIC insertion model corresponding to a CIDR-based zone model.
- Insertion steps:
  1. Apply untagged policy-based routes to the trusted VPC to steer HA VPN traffic to the internal load balancer (source and destination CIDR ranges that provide traffic symmetry).
  2. Apply policy-based routes to the Cloud Interconnect connections in the untrusted VPC to steer incoming traffic to the internal passthrough Network Load Balancer (regional routes).
  3. Make all NVA interfaces the target of a skip policy-based route.
  4. Apply static routes to the application VPCs to steer traffic to the NVA internal load balancers in the trusted VPC (regionally scoped with network tags).

## Options / Props

| Mode | Topology | Zones | Source's position |
|---|---|---|---|
| Single-NIC NVA | Flexible; policy-based routes; works with many inter-VPC topologies; autoscaling | CIDR-based perimeter policies | Recommended for Cross-Cloud Network |
| Multi-NIC NVA | More static; NVAs bridge VPCs holding the interfaces; trusted and untrusted VPCs | Interface-based security zones | Use when the design requires multi-NIC / interface-based zones |

| Firewall policy type | Scope |
|---|---|
| Hierarchical firewall policy | Organization or folder; can `goto_next` to lower-level policies; cannot be overridden by lower levels |
| Global network firewall policy | One VPC network, all regions |
| Regional network firewall policy | One VPC network, one region |

## Notes

- The tables in Options / Props summarize the source's prose; the source has no such tables.
- Source: https://docs.cloud.google.com/architecture/ccn-distributed-apps-design/security (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Cloud NGFW, firewall policies and policy-based route setup belong to the `gcp-networking` skill.

## Related

- [ccn-distributed-apps-design.md](./ccn-distributed-apps-design.md)
- [connectivity-internal-dns.md](./connectivity-internal-dns.md)
- [ccn-nva-ra-architecture.md](./ccn-nva-ra-architecture.md)
