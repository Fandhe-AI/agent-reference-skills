---
source: https://docs.cloud.google.com/vmware-engine/docs/workloads/nsxt-layer2-stretch
---

# Stretch on-premises Layer 2 networks to a private cloud using NSX

How to stretch a Layer 2 network from on-premises to a VMware Engine private cloud with NSX-based Layer 2 VPN: an NSX-T Autonomous Edge on-premises acts as the Layer 2 VPN client and an L2 VPN server runs on a tier-0 or tier-1 gateway in NSX-T Manager of the private cloud. To use an HCX network extension instead, see the VMware HCX documentation.

## Signature / Usage

### Sign in to NSX-T Manager (private cloud)

The twin has no code. The NSX-T Manager of the private cloud is where you create the IPSec and L2 VPN services, the L2 VPN session and the stretched segment. The command below, from the gcloud help, returns the NSX sign-in credentials.

```bash
gcloud vmware private-clouds nsx credentials describe \
    --private-cloud=my-private-cloud --location=us-west2-a \
    --project=my-project
```

### Deployment steps

1. On-premises: deploy the NSX-T Autonomous Edge (Layer 2 VPN client) on a trunk port group (VLAN type **VLAN trunking**; **Promiscuous mode** and **Forged transmits** set to **Accept**; **Load balancing** set to **Use explicit failover order**; **Active uplinks** uplink1, **Standby uplinks** uplink2). Deploy the NSX Edge OVA with the **Large** configuration, network 0 (eth1) management, network 1 (eth2) uplink, network 2 (eth3) trunk, network 3 (eth4) HA; select **Is Autonomous Edge**. The **External Port** format is `VLAN ID,Exit Interface,IP,Prefix Length` (example `2871,eth2,172.16.8.46,28`); the **HA Port** format is `VLAN ID,exitPnic,IP,Prefix Length` (example `2880,eth4,172.16.8.46,28`).
2. Private cloud: in NSX-T Manager create an IPSec VPN service, a local endpoint, an L2 VPN Server service on the same tier-0 or tier-1 gateway, an L2 VPN session (remote IP = autonomous edge uplink IP, pre-shared key, tunnel interface IP), and a segment (**Connected Gateway** None, **Transport Zone** TZ-Overlay, the L2 VPN session, a unique **VPN Tunnel ID** such as 100). Download the session config and copy the `peer_code` string.
3. Advertise the IPSec local endpoint to the external network: for tier-0, select **IPSec Local IP** under Route Re-Distribution and add a **Route Aggregation** prefix with **Summary-Only** Yes; for tier-1, aggregate the local endpoint subnet on tier-0 and enable the **IPSec Local Endpoint** route advertisement toggle.
4. On-premises: in the autonomous edge add an L2 VPN session (local IP, remote IP, peer code), add a port for the VLAN to extend (exit interface, for example eth2), attach the port to the session with the same tunnel ID; the session shows **Status** "UP".
5. Optional: deploy a secondary autonomous edge in HA mode (**Secondary API Node**, primary node management IP, username, password and API thumbprint from `get certificate api thumbprint`). The result has a **High Availability Status** of **Active**.

## Options / Props

### Prerequisites

| Item | Requirement |
|------|-------------|
| Connectivity | On-premises connected to the VPC network (Cloud VPN or Cloud Interconnect); routing path between the tier-0 or tier-1 gateway and the autonomous edge client |
| Ports | UDP 500 and 4500 between the autonomous edge uplink IP and the local endpoint IP on the tier-0 or tier-1 gateway |
| vSphere | 6.7U1+ or 6.5P03+, Enterprise Plus license (vSphere Distributed Switch) |
| Latency | Round-trip time less than or equal to 150 ms (needed for vMotion across the two sites) |
| VLANs | Two on-premises VLANs for the autonomous edge appliance |

### Supported vSphere versions and network adaptors

| vSphere version | Source vSwitch type | Virtual NIC driver | Target vSwitch type | Supported? |
|---|---|---|---|---|
| All | DVS | All | DVS | Yes |
| vSphere 6.7UI or higher, 6.5P03 or higher | DVS | VMXNET3 | N-VDS | Yes |
| vSphere 6.7UI or higher, 6.5P03 or higher | DVS | E1000 | N-VDS | Not supported, per VMware |
| vSphere 6.7UI or 6.5P03, NSX-V or versions below NSX-T2.2, 6.5P03 or higher | All | All | N-VDS | Not supported, per VMware |

### Sample Layer 2 VPN deployment

| Network property | Value |
|---|---|
| Stretched on-premises VLAN / CIDR | 2875 / 172.16.8.16/28 |
| Management VLAN / CIDR | 2880 / 172.16.8.0/28 |
| Uplink VLAN / CIDR | 2871 / 172.16.8.32/28 |
| Primary edge management / uplink / HA IP | 172.16.8.14 / 172.16.8.46 / 172.16.8.12 |
| Secondary edge management / HA IP | 172.16.8.13 / 172.16.8.11 |
| Local endpoint IP / network | 192.168.198.198 / 192.168.198.198/31 |
| Tunnel interface | 192.168.199.1/30 |
| Stretched segment | L2 VPN-Seg-test (CIDR 172.16.8.16/28) |
| Loopback interface (NAT IP address) | 104.40.21.81 |

## Notes

- Advantages over an HCX network extension: trunk interface support, higher throughput, fewer upgrades and less downtime, and it works on an on-premises vSphere Standard license (HCX network extension needs Enterprise Plus).
- Contact Cloud Customer Care to download the correct NSX Edge for VMware ESXi version; it must be compatible with the NSX-T Manager version in the private cloud.
- Forged transmits and promiscuous mode set to Accept on the trunk port group open that port group to all traffic seen on it; the source requires it for this design.
- The pre-shared key and peer code are credentials; do not paste them into shared documents.
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/vmware/private-clouds/nsx/credentials/describe (gcloud 593.0.0 help)
- The source also shows the NSX-T Manager and autonomous edge Console steps in full; they are summarized above.
- Cloud VPN, Cloud Interconnect and DNS forwarding are covered by `gcp-networking`.
- Source: https://docs.cloud.google.com/vmware-engine/docs/workloads/nsxt-layer2-stretch (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [migrate-workloads.md](./migrate-workloads.md)
