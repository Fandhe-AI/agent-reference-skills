---
source: https://docs.cloud.google.com/vmware-engine/docs/networking/vmware-engine-network
---

# About VMware Engine networks

A VMware Engine network provides network connectivity between one or more private clouds, Virtual Private Cloud (VPC) networks and on-premises networks. Standard VMware Engine networks are global; Legacy VMware Engine networks are regional and exist only in projects created before November 2023.

## Signature / Usage

### Create a standard network

```bash
gcloud vmware networks create my-network --type=STANDARD \
    --location=global --project=my-project
```

### Standard vs legacy

- Standard: global; connect a VPC network with VPC Network Peering to the VMware Engine network. Create one or more standard networks in a project to isolate private clouds from each other.
- Legacy: regional; named `<region>-default`; one is required in each region that contains a private cloud. Connect a VPC network by enabling private services access and creating a private connection. A legacy network can only connect to service producer networks in its own region, so create separate private connections per region.
- Only projects created before November 2023 can use Legacy VMware Engine networks. They cannot be created in projects created after November 2023.

## Options / Props

| Topic | Standard network | Legacy network |
| --- | --- | --- |
| Scope | Global | Regional |
| VPC connectivity | VPC Network Peering | Private services access + private connection |
| Google Cloud DNS resolution of the management zone | Automatic management DNS zone binding when the network is VPC peered | Automatic DNS peering when a private connection is created |
| Private cloud workload VM DNS | Cloud DNS server of the private cloud; bind Cloud DNS zones to the network | Cloud DNS is not configured automatically; use Cloud DNS (inbound DNS forwarding on the VPC network) or a third-party DNS solution |
| Management appliance DNS | Authoritative Cloud DNS zone per private cloud | Conditional DNS forwarding rules configured in each private cloud |

## Notes

- Each private cloud creates an authoritative Cloud DNS zone used to resolve management appliances such as vCenter Server, NSX Manager and HCX. On-premises resolution: see the DNS pages of this skill (sibling category).
- Private Google Access for VMware Engine: configure the DNS server in the VMware Engine environment to use the private virtual IP address. The domain `private.googleapis.com` uses `199.36.153.8/30`.
- The private cloud DNS server IP is shown on the private cloud Summary page under Private cloud DNS servers (Console steps omitted).
- Generic VPC, Cloud VPN and Cloud Interconnect content belongs to `gcp-networking`; this skill covers only the VMware Engine side.
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/vmware/networks/create (gcloud 593.0.0 help)
- Source: https://docs.cloud.google.com/vmware-engine/docs/networking/vmware-engine-network (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-vmware-engine-network.md](./create-vmware-engine-network.md)
- [peer-vpc-network.md](./peer-vpc-network.md)
- [setup-private-service-access.md](./setup-private-service-access.md)
- [network-policies.md](./network-policies.md)
