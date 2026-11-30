---
source: https://docs.cloud.google.com/vmware-engine/docs/vmware-solution/architecture
---

# VMware solution architecture, VCF components, and NSX routing

VMware solution runs VMware Cloud Foundation (VCF) 9.1 on dedicated Compute Engine bare-metal instances in your Google Cloud project. The instances connect directly to your VPC network and use local NVMe SSDs for VMware vSAN storage. This page merges the architecture overview, the VCF domains and appliances, and the NSX overlay and edge routing options.

## Signature / Usage

### Create a Layer 2 management subnet

Subnets that carry ESXi and VCF traffic use the `ARP_BROADCAST_PRIMARY_RANGE_WITH_LEARNING` resolve-subnet-mask mode (see node-networking.md for constraints).

```bash
gcloud compute networks subnets create SUBNET_NAME \
    --network=VPC_NAME \
    --region=REGION \
    --range=SUBNET_RANGE \
    --resolve-subnet-mask=ARP_BROADCAST_PRIMARY_RANGE_WITH_LEARNING \
    --enable-private-ip-google-access
```

### NSX north-south routing options

- Option 1, VPC static routing (active-standby): custom static routes in the VPC route table name the NSX overlay workload CIDR blocks as destination and the NSX Edge floating VIP (or internal load balancer forwarding rule) as next hop. With a regional internal backend service using the `GARP_RA` high-availability policy (or an alias IP range handover), traffic redirects to the standby Edge if the active Edge fails. Best for smaller deployments or static overlay topologies.
- Option 2, dynamic BGP routing by using Network Connectivity Center Router Appliance (active-active): the NSX Tier-0 gateway peers with Cloud Router over BGP, advertises overlay segment CIDRs, and learns VPC and on-premises routes (`0.0.0.0/0` or specific prefixes) through custom route advertisements. ECMP across up to eight active NSX Edge nodes per Tier-0 gateway, with BFD for failover.

## Options / Props

### Supported bare-metal machine type

| Machine type | vCPUs (physical cores) | Memory (GiB) | Local NVMe SSD storage (TiB) | Network bandwidth |
|---|---|---|---|---|
| `z3-highmem-192-highlssd-metal` | 192 (96) | 1,536 | 70.31 | 200 Gbps |

### Infrastructure component alignment

| Google Cloud construct | VCF / VMware counterpart |
|---|---|
| Consumer project and VPC network | Top-level administrative boundary containing VPC network, subnets, firewall rules, and compute resources |
| Bare-metal nodes (`z3-highmem-192-highlssd-metal`) | ESXi hosts with local NVMe SSDs |
| Spread placement policies | Physical distribution of instances in a zone to protect vSphere clusters |
| Availability domains | Map 1:1 to VMware vSAN fault domains |

### VCF management appliances

| Appliance type | Purpose | Simple topology VMs | HA topology VMs |
|---|---|---|---|
| SDDC Manager | Automates deployment, configuration, and lifecycle management of VCF components | 1 | 1 |
| vCenter Server | Centralized management of ESXi hosts, clusters, and virtualized compute resources | 1 | 1 |
| NSX Manager | Network virtualization and security management | 1 | 3 (plus cluster VIP) |
| VCF Fleet Manager | Fleet-level management for multi-site VCF orchestration | 1 | 1 |
| VCF Operations | Performance monitoring, log analytics, capacity planning | 1 | 3 (primary, replica, and data node plus load balancer VIP) |
| VCF Automation | Self-service cloud automation, provisioning, catalog orchestration | 1 | 3 (clustered plus VIP) |
| Collector appliance | Gathers metrics, traces, and telemetry across VCF services | 1 | 1 |
| NSX Edge | Tier-0 and Tier-1 north-south routing and edge connectivity | 2 | 2 or more (scales up to 8 active edges based on throughput requirements) |

### Underlay and overlay

| Layer | Components | Responsibilities |
|---|---|---|
| Google Cloud VPC underlay | ESXi hosts (primary NICs and Dynamic NICs), VCF management VMs (vCenter Server, SDDC Manager, NSX Manager cluster, VMware HCX), VPC subnets (`Management`, `vSAN`, `vMotion`, `NSX-TEP`, `NSX-Uplink`), regional internal load balancers, Network Connectivity Center Router Appliances | IP reachability between VMkernel ports, hosts the VCF control plane, transports Geneve packets between host TEPs and Edge TEPs, connects on-premises networks, peered VPCs, and Google Cloud services |
| NSX SDN overlay | NSX Edge clusters (Tier-0 and Tier-1), overlay segments, workload VMs, Distributed Firewall and Gateway Firewall | Isolated Layer 2 domains and east-west routing, advertises workload CIDR blocks to the underlay through Tier-0, load balancing, NAT, edge security |

### Interfaces and VMkernel ports

| Interface | Traffic |
|---|---|
| `nic0` (primary) | Untagged ESXi management (`vmk0`), management VPC subnet |
| Dynamic NIC for vSAN (`nic0.VLAN_ID`) | Storage clustering (`vmk2`) |
| Dynamic NIC for vMotion (`nic0.VLAN_ID`) | Live VM migration (`vmk1`) |
| Dynamic NIC for NSX TEP (`nic0.VLAN_ID`) | Geneve tunnel endpoint traffic (`vmk10` or `vmk3`) |
| Additional Dynamic NICs (`nic0.VLAN_ID`) | Optional NSX Edge uplinks (`NSX-Uplink`) or dedicated VLAN workload segments |

## Notes

- Geneve encapsulation uses UDP port `6081` with an MTU of `8896` bytes between host TEPs. Tier-1 gateways provide east-west routing, DHCP, and gateway firewall rules; Tier-0 gateways provide north-south routing to the VPC.
- NSX Edge in option 2 needs VMware DRS `VM-Host` affinity rules that pin each NSX Edge VM to its designated ESXi host, so Cloud Router forwards BGP and data plane traffic to the right bare-metal host. Configure dual BGP sessions between each Edge uplink on `NSX-Uplink` and redundant Cloud Router interfaces.
- Storage uses vSAN Express Storage Architecture (ESA) on local NVMe (compression, encryption, RAID-5/RAID-6 erasure coding). Google Cloud NetApp Volumes can add NFS datastores (snapshots, cloning, replication) and iSCSI LUNs using multipathing over the VPC network.
- Topologies: a consolidated management domain plus VI workload domains in one VPC, each with dedicated `vSAN`, `vMotion`, and `NSX-TEP` subnets; or multiple VPCs mapped to separate Tier-0 gateways or Edge clusters.
- VCF domains: the management domain hosts vCenter Server, SDDC Manager, and the NSX Manager cluster; VI workload domains run tenant workloads; NSX Federation provides multi-site networking and security policy. Deploy VCF with your own portable VCF subscription.
- The VMware solution toolkit is an open-source collection of Terraform modules and Python scripts that provisions VPC and bare-metal resources, configures ESXi `vSwitch0` port groups and vSAN datastores, sets up Cloud DNS records, deploys the VCF Installer from the regional offline depot, and generates the VCF bring-up JSON.
- Zonal NEGs and regional internal passthrough Network Load Balancers with Fast IP Move (`GARP_RA`) support vMotion and HA for management appliances; all nodes of a vSphere cluster in one zone must be in the same NEG (see node-networking.md).
- Do not deploy the Private Service Connect endpoint (`GCE_ENDPOINT`) in a Layer 2 ARP broadcast or VLAN-tagged node subnet; use a dedicated standard subnet. Enabling Private Google Access (`--enable-private-ip-google-access`) is required with the Cloud DNS internal resolver and the regional offline depot through Private Service Connect.
- Snippet taken from https://docs.cloud.google.com/vmware-engine/docs/vmware-solution/architecture-node-networking
- Source: https://docs.cloud.google.com/vmware-engine/docs/vmware-solution/architecture (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/vmware-engine/docs/vmware-solution/concepts-vcf (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/vmware-engine/docs/vmware-solution/architecture-nsx (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Distance: `gcp-networking` holds VPC, Cloud Router, Network Connectivity Center and Private Service Connect; `gcp-load-balancing` holds Cloud Load Balancing; `gcp-compute` holds Compute Engine.

## Related

- [node-networking.md](./node-networking.md)
- [capacity-management.md](./capacity-management.md)
- [deploy.md](./deploy.md)
