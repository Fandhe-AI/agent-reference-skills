---
source: https://docs.cloud.google.com/vmware-engine/docs/vmware-solution/architecture-node-networking
---

# Underlay VPC networking, Layer 2 MAC learning, DNS, and appliance load balancing

In VMware solution, ESXi VMkernel interfaces map to Compute Engine primary and dynamic virtual network interfaces, with dedicated VPC subnets, 802.1Q VLAN tagging, Layer 2 MAC learning, and internal IPAM. Management appliances on the VPC underlay use regional internal passthrough Network Load Balancers and zonal NEGs (Fast IP Move, `GARP_RA`) for high availability and vMotion.

## Signature / Usage

### Create a management subnet with ARP broadcasting and MAC learning

```bash
gcloud compute networks subnets create SUBNET_NAME \
    --network=VPC_NAME \
    --region=REGION \
    --range=SUBNET_RANGE \
    --resolve-subnet-mask=ARP_BROADCAST_PRIMARY_RANGE_WITH_LEARNING \
    --enable-private-ip-google-access
```

Replace `SUBNET_NAME` (new subnet), `VPC_NAME` (target VPC network), `REGION`, and `SUBNET_RANGE` (a primary IPv4 CIDR range of `/24` or smaller, for example `10.200.0.0/24`).

### Allowlist Layer 2 connectivity

VMware solution requires subnets with **Resolve Subnet Mask** set to **Broadcast primary range only with learning**. Open a support ticket in the Google Cloud console Support Center with Product `Google Cloud VMware Engine`, Priority `P2`, Category `Network Connectivity`, Business Impact `General Technical question`, and details `Allowlist L2 network connectivity for my project` plus project ID, project number, and the target region and zone.

## Options / Props

### Core underlay subnets (minimum four per standard VCF cluster)

| Subnet class | Traffic type | VLAN mapping | Purpose |
|---|---|---|---|
| Management (`MGMT`) | Underlay control | Native (untagged) | ESXi host management (`vmk0`); hosts SDDC Manager, vCenter Server, and NSX Manager nodes |
| vSAN | Storage | Tagged (for example, VLAN 2) | Storage replication between ESXi local NVMe SSDs (`vmk2`) |
| vMotion | Live migration | Tagged (for example, VLAN 3) | Live VM migration between ESXi hosts (`vmk1`) |
| NSX TEP | Geneve overlay TEP | Tagged (for example, VLAN 4) | Host-to-host Geneve tunnel traffic (`vmk10`) |

### Subnet broadcast modes

| Mode | Behavior |
|---|---|
| `ARP_BROADCAST_PRIMARY_RANGE` | Broadcasts ARP and GARP queries across all instances on the subnet; the owner of the target IP responds directly. |
| `ARP_BROADCAST_PRIMARY_RANGE_WITH_LEARNING` | Required for VMware solution. Also learns and caches IP-to-custom-MAC mappings; falls back to the default Google Cloud-assigned MAC if no custom mapping exists for an endpoint's primary IP; packets to any other unmapped IP are dropped. |

### Constraints and limits

| Item | Constraint |
|---|---|
| Immutability | `--resolve-subnet-mask` must be set at subnet creation and can't be changed. |
| Subnet purpose and IP version | `PRIVATE` purpose, IPv4-only CIDR ranges. |
| Primary range size | MAC learning only on primary IPv4 ranges of `/24` or smaller; not on secondary ranges. |
| Endpoint quota | Up to 64 connected VM network interfaces per subnet with broadcast modes. |
| Broadcast subnet quota | Up to 64 broadcast-enabled subnets per region per VPC network; quota increases aren't supported. |
| ARP throttling | ARP and GARP requests above 16 QPS on a 64-instance subnet are dropped. |
| DHCP and metadata server | DHCP requests from custom MAC addresses are dropped; the metadata server exposes only default Google Cloud-assigned MACs. |
| Target instances | Can't reference network interfaces in ARP-broadcast-enabled subnets. |
| VPC MTU | Set to `8896` bytes and match it in VDS, VMkernel adapters, and NSX profiles. |

### MAC learning methods

| Method | Description |
|---|---|
| Gratuitous ARP (GARP) | Monitors the subnet for GARP announcements from ESXi VMkernel ports and migrating appliances. |
| Active probing | Probes IPs in the subnet's primary CIDR range and uses ARP responses to populate the MAC cache. |

### IP address allocation

| Method | Description |
|---|---|
| Ephemeral (Automatic) | Leased from the subnet pool, bound to the instance lifecycle. The VCF installer sorts and assigns vMotion and vSAN IPs sequentially, so prefer custom or reserved allocations. |
| Ephemeral (Custom) | Explicitly specified from unallocated addresses in the subnet range. |
| Reserved static | VPC IP address objects that remain reserved regardless of instance state; use for ESXi host interfaces and floating appliances (vCenter Server, SDDC Manager, NSX Manager VIPs). |

### Load balancing for underlay appliances

| Construct | Details |
|---|---|
| Zonal NEG | Type `GCE_VM_IP_DEDICATED_BACKEND` in the target subnet; groups the primary or dynamic NICs of all ESXi instances in the cluster's vMotion mobility domain; shared by all appliance load balancers of the same cluster and subnet; only one NEG per zone per backend service. |
| Regional backend service | `loadBalancingScheme: INTERNAL`, `protocol: UNSPECIFIED`, `haPolicy` with `fastIPMove: GARP_RA`. |
| Regional internal passthrough Network Load Balancer | Forwarding rule on the appliance's reserved VIP; a backend service with broadcast NEGs can be referenced by only one forwarding rule. |

## Notes

- Compute Engine VMs use fixed MACs (`42:01:ac:...`); ESXi hosts, VMkernel ports, and appliances use VMware OUI ranges (such as `00:50:56:...` or `00:0c:29:...`), hence the learning mode.
- A single `nic0` / `vmnic0` is an SDN abstraction over redundant physical paths, so hypervisor-level NIC teaming isn't needed; host events are covered by vSphere HA and node replacement.
- Dynamic interfaces `nic0.VLAN_ID` are attached to the primary interface with explicit `--vlan` metadata at provisioning; VDS port groups carry matching 802.1Q VLAN IDs.
- DNS: VCF requires forward (`A`) and reverse (`PTR`) records for all hosts, appliances, and cluster endpoints; missing records fail SDDC Manager bring-up and certificate validation. Underlay hosts can use the Cloud DNS internal resolver `169.254.169.254`, or an inbound server policy created in a standard (non-Layer 2 broadcast) subnet. Create private reverse zones (for example `0.200.10.in-addr.arpa.` for `10.200.0.0/24`). Don't use `DNS_RESOLVER` IPs or `GCE_ENDPOINT` Private Service Connect endpoints in Layer 2 ARP broadcast or VLAN-tagged node subnets.
- NSX overlay guest VMs can't query `169.254.169.254` because link-local addresses aren't routed over Geneve tunnels; point them at corporate DNS or the inbound policy's static IPs through the Tier-0 gateway.
- HA policy rules on broadcast subnets: only `INTERNAL` passthrough load balancers; all backend NEGs of a backend service in the same VPC subnet; backends in an ARP broadcasting subnet must be attached at creation and can't be swapped for non-broadcast backends. To prevent HA policy cross-claiming, include the same set of ESXi host backends (all hosts in the cluster's zonal NEG) across all HA policy backend services in that subnet.
- vMotion and failover rely on the appliance emitting a GARP frame; the load balancer then steers VIP traffic to the target host interface.
- Source: https://docs.cloud.google.com/vmware-engine/docs/vmware-solution/architecture-node-networking (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/vmware-engine/docs/vmware-solution/architecture-network-appliances (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Distance: `gcp-networking` holds VPC, Cloud DNS and Private Service Connect; `gcp-load-balancing` holds Cloud Load Balancing and NEGs; `gcp-compute` holds the machine-generated `gcloud compute` pages.

## Related

- [architecture.md](./architecture.md)
- [known-issues.md](./known-issues.md)
- [vcf-appliance-addition.md](./vcf-appliance-addition.md)
