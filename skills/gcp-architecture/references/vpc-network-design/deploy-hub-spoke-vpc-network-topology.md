---
source: https://docs.cloud.google.com/architecture/deploy-hub-spoke-vpc-network-topology
---

# Hub-and-Spoke VPC Network Topology: Three Architectural Options

Three architectural options for a hub-and-spoke network topology in Google Cloud: one using Network Connectivity Center (NCC), one using VPC Network Peering, and one using Cloud VPN. An enterprise can separate workloads into individual VPC networks for billing, environment isolation, and other considerations, yet need to share specific resources such as a shared service or a connection to on-premises. The shared resource then sits in a hub network (called the *routing* network in the document) and other VPC networks attach as spokes (the *workload* networks).

## Signature / Usage

### Context

- In the example, separate workload VPC networks are used for the workloads of individual business units in a large enterprise. Each workload VPC network connects to a central routing VPC network that contains shared services and can serve as the sole entry point to the cloud from the enterprise's on-premises network. More workload VPCs can be added.

### Architecture using NCC

- NCC has a hub resource that provides control plane management, "but it's not a hub network for the data plane".
- NCC can connect the networks using a star (hub-and-spoke) or mesh topology. A star topology prevents inter-VPC-spoke (workload VPC) communication while the mesh topology does not.
- The routing (hub) VPC network connects to on-premises using Cloud VPN or Cloud Interconnect connections.
- Dynamic routes can be propagated across VPC networks.
- Private Service Connect routes are transitive between workload VPCs.
- Private services access routes are transitive between workload VPCs through producer spokes for many Google-provided services. For services whose routes are not transitive, a workaround is to connect the consumer VPC network to the routing VPC network by using Cloud VPN instead of NCC.
- All VMs in the peered networks can communicate at the full bandwidth of the VMs.
- Each workload VPC and the routing VPC network has a Cloud NAT gateway for outbound internet communication.
- DNS peering and forwarding is set up so workloads in workload VPCs can be reached from on-premises.

### Architecture using VPC Network Peering

- VPC Network Peering enables communication using internal IP addresses between resources in separate VPC networks; traffic stays on Google's internal network and does not traverse the public internet.
- Each workload (spoke) VPC network has a peering relationship with a central routing (hub) VPC network, which connects to on-premises using Cloud VPN or Cloud Interconnect.
- All VMs in the peered networks can communicate at the full bandwidth of the VMs.
- "VPC Network Peering connections are not transitive." The on-premises and workload VPC networks can exchange traffic with the routing network, but not with each other. To provide shared services, either put them in the routing network or connect them to the routing network by using Cloud VPN.
- Each workload VPC and the routing VPC network has a Cloud NAT gateway; DNS peering and forwarding is set up so workloads can be reached from on-premises.

### Architecture using Cloud VPN

- The scalability of a peering-based hub-and-spoke is subject to VPC Network Peering limits, and peering does not allow transitive traffic beyond the two networks in a peering relationship. The Cloud VPN architecture overcomes these limitations.
- IPsec VPN tunnels connect each workload (spoke) VPC network to a routing (hub) VPC network.
- A DNS private zone exists in the routing network, and a DNS peering zone and private zone exist in each workload network.
- Connections are transitive: the on-premises and spoke VPC networks can reach each other through the routing network, though this can be restricted.
- Bandwidth between networks is limited by the total bandwidths of the tunnels.
- Each workload (spoke) VPC and the routing VPC network has a Cloud NAT gateway for outbound internet communication; VPC Network Peering does not provide for transitive route announcements; DNS peering and forwarding is set up so workloads can be reached from on-premises.

### Design alternatives

- **Inter-spoke connectivity using a gateway in the routing VPC network**: to enable inter-spoke communication, deploy a network virtual appliance (NVA) or a next-generation firewall (NGFW) on the routing VPC network to serve as a gateway for spoke-to-spoke traffic.
- **Multiple Shared VPC networks**: create a Shared VPC network for each group of resources to isolate at the network level (for example one for production and one for development), then peer the two VPC networks to enable inter-VPC communication. Resources in individual projects for each application or department use services from the appropriate Shared VPC network. For connectivity to your on-premises network, use separate VPN tunnels for each VPC network, or separate VLAN attachments on the same Dedicated Interconnect connection.

## Options / Props

### Summary of options

| Option | Bandwidth | Transitivity |
|---|---|---|
| NCC | Full bandwidth between workload VPCs | Provides transitivity between workload VPCs |
| VPC Network Peering | Full bandwidth between workload VPCs and the routing VPC | No transitivity among workload VPCs; supports routing to NVAs in other VPCs |
| Cloud VPN | Total bandwidth (ingress plus egress) between networks limited to the bandwidths of the tunnels; additional tunnels can be added | Allows transitive routing |

### Common elements across the three architectures

| Element | NCC | VPC Network Peering | Cloud VPN |
|---|---|---|---|
| On-premises connection | Cloud VPN or Cloud Interconnect to the routing VPC | Cloud VPN or Cloud Interconnect to the routing VPC | Not stated in the Cloud VPN list |
| Outbound internet | Cloud NAT gateway in each workload VPC and the routing VPC | Same | Same |
| DNS | DNS peering and forwarding so workloads can be reached from on-premises | Same | DNS private zone in routing network; DNS peering zone and private zone in each workload network; DNS peering and forwarding |

## Notes

- Source inconsistency: the source says that "the on-premises and workload VPC networks can exchange traffic with the routing network, but not with each other." That holds only without extra route configuration. The VPC Network Peering documentation (https://docs.cloud.google.com/vpc/docs/vpc-peering, retrieved 2026-11-30) states that "VPC Network Peering does not provide transitive routing": if `net-a` peers with both `net-b` and `net-c`, there is no connectivity between `net-b` and `net-c`. It also states that a network administrator "controls the export of that network's static and dynamic routes---together---by using the `--export-custom-routes` flag", and that the peer "controls the import of those static and dynamic routes by using the `--import-custom-routes` flag". For a peered VPC network to reach an on-premises network connected to the local network through Cloud VPN, Cloud Interconnect, or a Router appliance, the local network enables custom route export and the peer enables custom route import. For the reverse path, the page states that the local network "must configure Cloud Router custom advertisement mode" and that "The content of those custom advertised routes must include the subnet IP address ranges of the peered VPC network." Non-transitivity means two networks that each peer with a third cannot reach each other through it; static and dynamic routes can still be exchanged across one peering when you configure it. VPC Network Peering is covered by gcp-networking. Workload VPC networks peered with the routing network still cannot reach each other through it.
- The tables in Options / Props summarize the source's prose; the source has no such tables. In the NCC option, transitivity between workload VPCs depends on the topology the source describes: a star topology prevents inter-VPC-spoke communication while the mesh topology does not.
- Network Connectivity Center, VPC Network Peering, Cloud VPN, and Cloud NAT product setup belongs to the `gcp-networking` skill. The source links the Terraform in `cloud-foundation-fabric` (`fast/stages/2-networking`), which belongs to `gcp-iac`, and the Cross-Cloud Network design guide, which is a separate category of this skill.
- Source: https://docs.cloud.google.com/architecture/deploy-hub-spoke-vpc-network-topology (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [implement-network-design-options-2-4.md](./implement-network-design-options-2-4.md)
- [best-practices-vpc-design-connectivity.md](./best-practices-vpc-design-connectivity.md)
- [implement-network-design-shared-steps-option-1.md](./implement-network-design-shared-steps-option-1.md)
