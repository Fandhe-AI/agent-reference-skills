---
source: https://docs.cloud.google.com/vpc/docs/about-private-service-connect-interfaces
---

# About Private Service Connect interfaces

A Private Service Connect interface is a network interface that lets a producer VPC network initiate connections to destinations in a consumer VPC network (managed service egress). It requests a connection to a network attachment; when the connection is accepted, Google Cloud assigns the interface an internal IP address from the consumer subnet of that attachment. Producer and consumer networks can be in different projects and organizations.

## Signature / Usage

### Reserve a static internal IP address (producer project)

```bash
gcloud compute addresses create ADDRESS_NAME \
    --project=PRODUCER_PROJECT \
    --region=REGION \
    --ip-version=IP_VERSION \
    --network-attachment=ATTACHMENT_URI
```

### Create a VM with a virtual Private Service Connect interface

```bash
gcloud compute instances create INSTANCE_NAME \
    --zone=ZONE \
    --machine-type=MACHINE_TYPE \
    --image-project=IMAGE_PROJECT \
    --image-family=IMAGE_FAMILY \
    --network-interface='subnet=PRODUCER_SUBNET,no-address' \
    --network-interface='network-attachment=ATTACHMENT_URI'
```

For a dynamic interface, use `network-attachment=ATTACHMENT_URI,vlan=VLAN_ID`.

### Add a dynamic interface to an existing VM

```bash
gcloud compute instances network-interfaces add INSTANCE_NAME \
    --zone=ZONE \
    --vlan=VLAN_ID \
    --parent-nic-name=PARENT_NIC_NAME \
    --network-attachment=ATTACHMENT_URI
```

`ATTACHMENT_URI` has the form `projects/CONSUMER_PROJECT_ID/regions/REGION/networkAttachments/ATTACHMENT_NAME`. `VLAN_ID` is an integer from 2 to 255, unique among the dynamic interfaces of one parent vNIC.

## Options / Props

### Interface types

| Item | Virtual | Dynamic |
|---|---|---|
| Based on | vNICs | Dynamic NICs |
| Maximum per VM (depends on the number of vCPUs) | 9 | 15 |
| Management | Added at VM creation; removed only by deleting the VM | Added or removed at any time without restarting the VM |
| Guest OS | Linux, Windows | Linux only; on Container-Optimized OS, milestone 129 or later |
| Several interfaces of one VM in the same RDMA-profile VPC network | Yes (Falcon VPC networks only) | No |

Both types can coexist on one VM.

### Keys of `--network-interface` for the interface

| Key | Description |
|---|---|
| `network-attachment` | URI of the consumer's network attachment |
| `vlan` | VLAN ID; makes the interface dynamic |
| `private-network-ip` | URI of a reserved static internal IPv4 address; ephemeral if omitted |
| `internal-ipv6-address` | URI of a reserved static internal IPv6 address; ephemeral if omitted |
| `stack-type` | `IPV4_ONLY` (default), `IPV4_IPV6` or `IPV6_ONLY`; must be compatible with the stack type of the attachment's subnet |
| `aliases` | Alias IP ranges: specific ranges, specific IP addresses or prefix lengths, separated by semicolons; values of different types can't be mixed. For an address reserved from the attachment's subnet, give the IP address itself, not the resource URI. Instance templates support only prefix lengths |
| `enable-vpc-scoped-dns` | Enables VPC-scoped DNS resolution |

### Specifications

| Specifications |
|---|
| The VM needs at least two network interfaces: `nic0` connects to a producer subnet, and the others can be Private Service Connect interfaces. The producer subnet must be in the same region as the network attachment. |
| Each Private Service Connect interface of one VM must connect to a different network attachment with a different subnet, and to an attachment in a different VPC network unless the consumer network uses an RDMA network profile for Falcon VPC networks and the producer uses virtual interfaces. |
| Allocated IP addresses can't overlap with the subnets of the VM's other interfaces. If the attachment has too few IP addresses, creating the VM or adding the dynamic interface fails. |
| You must configure the guest OS manually to route traffic through the interface. |
| Alias IP ranges are supported and must come from the primary IPv4 range of the attachment's subnet. |
| The MTU of a dynamic interface must be less than or equal to the MTU of its parent interface. |
| Connections are bi-directional and transitive: producer workloads can reach workloads connected to the consumer network through Cloud VPN, Cloud Interconnect, VPC Network Peering or VPC spokes, if the consumer network configuration allows it. |

### Reserved IP addresses

| Reserved IP addresses |
|---|
| By default interfaces get ephemeral internal IP addresses, released when the VM or interface is deleted or replaced. |
| A static internal IP address is reserved in the producer project but allocated from the consumer attachment's subnet; other producers can't use it. |
| It can be the primary IP address of the interface, or individually reserved IPv4 addresses can be alias IPs. |
| It stays reserved after the VM or dynamic interface is deleted and can be reused. |
| Instance templates can't assign static IP addresses to these interfaces. For a MIG, create it from a template with ephemeral addresses, then assign reserved addresses to individual VMs. |
| It becomes unusable if the consumer deletes their project, replaces the attachment's subnet, or removes your authorization to use the attachment. Delete it to release it back to the consumer's subnet. |

### VPC-scoped DNS resolution

| VPC-scoped DNS resolution |
|---|
| Lets the interface resolve records in Cloud DNS private zones (including forwarding and peering zones) that are visible to the attachment's VPC network. |
| Enable it only when you create an instance or instance template, not when attaching a dynamic interface to an existing instance; then route the DNS queries of your consumer-facing workloads through the interface. |
| Supported for IPv4-only and dual-stack interfaces, not for IPv6-only interfaces. |
| This Cloud DNS traffic isn't visible in VPC Flow Logs. |
| Not supported on bare metal instances and sole-tenant nodes. Supported series: all 1st and 2nd generation machine series (except dynamic interfaces on C2 and C2D instances that consume a reservation), and C3, C3D, C4, C4A, C4D, N4, N4D, M3, M4, M4N, H3, H4D and Z3. |

### Limitations

| Limitations |
|---|
| A connection ends only when the producer deletes the VM or removes a dynamic interface, or when the consumer deletes the connected project or disables the Compute Engine API in it. Either consumer action stops the interface's VM. |
| External (publicly advertised) IP addresses can't be assigned to the interface. |
| The interface can't be the next hop of an internal forwarding rule. |
| It can't be associated directly with GKE nodes or Pods; use proxy VMs that have the interface. |
| VMs with these interfaces can't be part of backend services that target Compute Engine VMs. |

## Notes

- Google recommends avoiding multi-tenant designs in which several consumer projects connect to the same interface VM: one consumer ending its connection by one of the actions above stops the VM for all of them.
- Service class ID: some Google services provide one so that consumers can authorize the service in the attachment's accept list. If the attachment is configured to accept producers by service class ID, the producer must specify it when creating the interface, and creation fails without permission to use that ID.
- The API doesn't prevent dynamic interfaces on Windows VMs, but packets don't flow.
- VPC Service Controls is supported but requires additional routing configuration.
- Static internal IP addresses are generally available since 2026-12-01 and VPC-scoped DNS resolution since 2026-12-10 (VPC release notes, https://docs.cloud.google.com/vpc/docs/release-notes, retrieved 2026-12-24).
- Deleting a VM or an interface breaks its consumer connection; try changes on a disposable VM first.
- Snippets and `--network-interface` keys taken from https://docs.cloud.google.com/vpc/docs/create-manage-private-service-connect-interfaces (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0). The full flag list is in the `gcp-compute` skill.
- Source: https://docs.cloud.google.com/vpc/docs/about-private-service-connect-interfaces (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [about-network-attachments.md](./about-network-attachments.md)
- [private-service-connect.md](./private-service-connect.md)
