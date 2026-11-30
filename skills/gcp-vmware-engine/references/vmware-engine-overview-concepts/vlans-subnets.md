---
source: https://docs.cloud.google.com/vmware-engine/docs/concepts-vlans-subnets
---

# VLANs and subnets on VMware Engine

VMware Engine uses a VMware Engine network to connect one or more private clouds, Google Cloud VPC networks and on-premises networks. There are two network types: *Standard* (default for projects created in or after November 2023, global, uses VPC network peering) and *Legacy* (only projects created before November 2023, regional, uses private service access). Regardless of type, you create network segments (subnets) for workload VMs with NSX-T Data Center.

## Signature / Usage

### Set the CIDR range of a service subnet

Adapted (not in the official docs): `--location=us-west1` is written `--location=us-west1-a`, the zone named in the help's own description of the example.

```bash
gcloud vmware private-clouds subnets update my-subnet \
    --private-cloud=my-private-cloud --location=us-west1-a \
    --project=my-project --ip-cidr-range=10.0.0.0/24
```

### Management VLANs and subnets

- Google creates a VLAN (Layer 2 network) for each private cloud for the management network; Layer 2 traffic stays within the private cloud.
- For workload VMs you must create network segments on NSX Manager. Use any IP range that doesn't overlap with other networks in the private cloud, your on-premises network, the private cloud management network or the subnet ranges in any peered VPC network.
- Within a private cloud workload segments communicate by default. Between private clouds: Standard networks use VPC network peering (depends on your VPC configuration); Legacy networks keep east-west data in the same Layer 3 network over the local infrastructure of the region.

### Service subnets

- Created automatically for appliance or service deployments (storage, backup, DR, media streaming, high-scale throughput): `service-1`, `service-2`, `service-3`, `service-4`, `service-5`. VM traffic across a service subnet exits the ESXi host directly into Google Cloud networking. NSX gateway and distributed firewall rules don't apply to service subnets.
- VMware Engine does not allocate a CIDR range or prefix: you specify a non-overlapping range by editing the subnet; the first usable address becomes the gateway. Changing the CIDR of an existing service subnet may disrupt network availability for attached VMs.
- To connect a VM to a service subnet, create a vSphere Distributed Port Group in vCenter (**Datacenter-dvs > New Distributed Port Group**) mapping the service subnet ID to a network name, then select that network in the VM properties.

## Options / Props

### Management subnets created with a private cloud

| Subnet | Purpose |
| --- | --- |
| System management | VLAN and subnet for ESXi hosts' management network, DNS server, vCenter Server |
| VMotion | VLAN and subnet for ESXi hosts' vMotion network |
| VSAN | VLAN and subnet for ESXi hosts' vSAN network |
| NsxtEdgeUplink1 | VLAN and subnet for VLAN uplinks to an external network |
| NsxtEdgeUplink2 | VLAN and subnet for VLAN uplinks to an external network |
| HCXUplink | Used by HCX IX (mobility) and NE (extension) appliances to reach their peers and enable the HCX Cloud Service Mesh |
| NsxtHostTransport | VLAN and subnet for host transport zone |

### Distributed Port Group critical values

| Setting | Value |
| --- | --- |
| Port binding | static binding |
| Port allocation | elastic |
| Number of ports | 120 |
| VLAN type | VLAN |
| VLAN ID | the corresponding subnet ID in the subnets section of the VMware Engine interface |

### Recommended MTU settings

| VM traffic | MTU |
| --- | --- |
| Only to endpoints within a standard private cloud | up to 8800 bytes |
| Only to endpoints within a stretched private cloud | up to 8600 bytes |
| To or from a private cloud without encapsulation (VM to VM in another private cloud, on-premises endpoint, internet) | 1500 bytes (standard) |
| To or from the internet with large-packet UDP flows sensitive to fragmentation (public connections or IPs provided by VMware Engine) | 1370 bytes or lower; MSS clamping generally resolves TCP fragmentation |
| To or from a private cloud with encapsulation (on-premises or other private cloud) | calculate from VPN endpoint configuration; generally 1350-1390 bytes or lower |

The default MTU on the HCX uplink profile is 1440 bytes.

## Notes

- Source: https://docs.cloud.google.com/vmware-engine/docs/concepts-vlans-subnets (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/vmware/private-clouds/subnets/update (gcloud 593.0.0 help).
- Corrected from the official docs: the help example passes `--location=us-west1` (a region) although its description says the private cloud is in "project my-project and zone us-west1-a"; a private cloud is located in a zone (Discovery `privateClouds.subnets.patch`: "For example: `projects/my-project/locations/us-central1-a/privateClouds/my-cloud/subnets/my-subnet`"), so the example uses `us-west1-a`. Only `--ip-cidr-range` can be updated, and the command is synchronous.
- The source also shows a diagram and Console steps for distributed port groups.
- Changing a service subnet CIDR can interrupt connected VMs: try it in a disposable private cloud first.
- Distance: VPC network peering, Cloud VPN and Cloud Interconnect are in `gcp-networking`. Networking requirements: https://docs.cloud.google.com/vmware-engine/docs/quickstart-networking-requirements.

## Related

- [vpn-gateways.md](./vpn-gateways.md)
- [overview.md](./overview.md)
- [high-availability.md](./high-availability.md)
