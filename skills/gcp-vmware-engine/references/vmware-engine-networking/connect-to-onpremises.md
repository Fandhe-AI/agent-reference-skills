---
source: https://docs.cloud.google.com/vmware-engine/docs/networking/howto-connect-to-onpremises
---

# Connect from on-premises to VMware Engine

Connecting an on-premises network to a standard or stretched private cloud uses Cloud VPN or Cloud Interconnect to a VPC network, then a connection from the VPC network to the VMware Engine network. This page also covers the point-to-site VPN client connection to a private cloud.

## Signature / Usage

The VPC-to-VMware Engine step for a standard network is VPC Network Peering:

Adapted (not in the official docs): `--location=global` is added to name the location explicitly (the gcloud 593.0.0 help defaults it to `global`).

```bash
gcloud vmware network-peerings create NETWORK_PEERING_ID \
  --location=global \
  --description="DESCRIPTION" \
  --peer-network-type=STANDARD \
  --peer-network=VPC_NETWORK_ID \
  --vmware-engine-network=VMWARE_NETWORK_ID
```

## Options / Props

| Network type | Connection from the VPC network |
| --- | --- |
| Standard VMware Engine network | VPC Network Peering |
| Legacy VMware Engine network | Private services access and a private connection |

| On-premises link | Routing requirement |
| --- | --- |
| Any (legacy network) | Enable Import/export custom routes on the VPC network peering associated with private services access so routes advertised from on-premises propagate to the VMware Engine region |
| Cloud VPN | Add VMware Engine networks to the Cloud VPN tunnel |
| Cloud Interconnect | Add custom routes to the Cloud Router that terminates the Interconnect attachment |

## Notes

- Warning (source): use of HCX requires either Cloud VPN or Cloud Interconnect based connectivity between your on-premises network and your VMware Engine network.
- Stretched private clouds: migration tools are the same as for standard private clouds; VMware HCX is the default tool and comes bundled. HCX Cloud Manager is deployed automatically to the primary zone; use affinity rules so HCX service appliances are created in the primary zone. After a site-level failover (complete zone failure), HCX Manager and service appliances start on the surviving zone.
- Point-to-site VPN (source page `howto-vpn-connect`): requires an existing point-to-site VPN gateway. You need a VPN client (for example OpenVPN GUI on Windows, Viscosity on macOS) and a connection profile (VPN configuration file) downloaded from the gateway. In Viscosity: Add > Import connection > From file, select the `.ovpn` file for the protocol, connect from the Viscosity menu. A point-to-site connection resolves DNS names of the first private cloud you create; for other private clouds, edit the connection Networking tab: Servers = the private cloud DNS server IPs (comma or space separated), Domains = `gve.goog`, and select Ignore DNS settings sent by VPN server. To connect to your first private cloud again, remove these settings. For site-to-site use Cloud VPN or Cloud Interconnect instead.
- Generic Cloud VPN / Cloud Interconnect / VPC content belongs to `gcp-networking`; point-to-site VPN gateways are described in this skill's overview category.
- Snippet taken from https://docs.cloud.google.com/vmware-engine/docs/networking/peer-vpc-network
- Adapted from the official docs: the `gcloud vmware network-peerings create` example had no `--location`; the gcloud 593.0.0 help defaults the location to `global` ("set location as 'global' (default)"), and `--location=global` is written out to name it explicitly. VPC network peerings are global resources (`networkPeerings` under `locations/global` in the Discovery document).
- Source: https://docs.cloud.google.com/vmware-engine/docs/networking/howto-connect-to-onpremises and https://docs.cloud.google.com/vmware-engine/docs/networking/howto-vpn-connect (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [peer-vpc-network.md](./peer-vpc-network.md)
- [setup-private-service-access.md](./setup-private-service-access.md)
- [vmware-engine-network.md](./vmware-engine-network.md)
