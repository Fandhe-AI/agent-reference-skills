---
source: https://docs.cloud.google.com/vmware-engine/docs/networking/peer-vpc-network
---

# Peer a VPC network

VPC network peerings define network connectivity between VMware Engine networks, Google VPCs and other services. This page creates peerings between a VMware Engine network and a VPC network or another VMware Engine network. This is the connection method for standard VMware Engine networks.

## Signature / Usage

### Peer a VMware Engine network `ven1` with a VPC network `vpc`

Adapted (not in the official docs): `--location=global` is added to name the location explicitly (the gcloud 593.0.0 help defaults it to `global`).

```bash
gcloud vmware network-peerings create NETWORK_PEERING_ID \
  --location=global \
  --description="DESCRIPTION" \
  --peer-network-type=STANDARD \
  --peer-network=VPC_NETWORK_ID \
  --vmware-engine-network=VMWARE_NETWORK_ID
```

```text
POST "https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/global/networkPeerings?network_peering_id=NETWORK_PEERING_ID" -d '{
"vmware_engine_network": "projects/PROJECT_ID/locations/global/vmwareEngineNetworks/VMWARE_NETWORK_ID",
  "description": "DESCRIPTION",
  "peer_network_type": "STANDARD",
  "peer_network": "projects/VPC_PROJECT_ID/global/networks/VPC_NETWORK_ID"
}'
```

### Peer two VMware Engine networks `ven1` and `ven2`

Adapted (not in the official docs): `--location=global` is added to name the location explicitly (the gcloud 593.0.0 help defaults it to `global`).

```bash
gcloud vmware network-peerings create NETWORK_PEERING_ID \
  --location=global \
  --description="DESCRIPTION" \
  --peer-network-type=VMWARE_ENGINE_NETWORK \
  --peer-network=VMWARE_NETWORK_ID_1 \
  --vmware-engine-network=VMWARE_NETWORK_ID_2
```

### List, edit, describe

Adapted (not in the official docs): `--location=global` is added to name the location explicitly (the gcloud 593.0.0 help defaults it to `global`).

```bash
gcloud vmware network-peerings list \
  --location=global
```

Adapted (not in the official docs): `--location=global` is added to name the location explicitly (the gcloud 593.0.0 help defaults it to `global`).

```bash
gcloud vmware network-peerings update NETWORK_PEERING_ID \
  --location=global \
  --description="Updated description of the network peering"
```

Adapted (not in the official docs): `--location=global` is added to name the location explicitly (the gcloud 593.0.0 help defaults it to `global`).

```bash
gcloud vmware network-peerings describe NETWORK_PEERING_ID \
  --location=global
```

```text
GET "https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/global/networkPeerings"
```

## Options / Props

### Peering types

| Type | Description |
| --- | --- |
| Standard | A connection from the VMware Engine network to a VPC within the same or different project |
| Shared VPC | A VMware Engine network can peer with Shared VPC; use standard peering |
| VMware Engine network | A connection between VMware Engine networks within the same or different project |
| Private services access | Used for private services access, for example to peer with services such as Cloud SQL |
| Google Cloud NetApp Volumes | A connection to Google Cloud NetApp Volumes |
| Third-party service | A connection to third-party services; most require manual reverse peering on the VPC network associated with the service |

### Routing limits

| Limit | Value |
| --- | --- |
| Routes a private cloud can receive | 200 (on-premises networks, peered VPC networks, other private clouds in the same VPC network; Cloud Router custom route advertisements per BGP session limit) |
| Unique routes advertised per region from VMware Engine to the VPC network using private services access | 250 (private cloud management ranges, NSX workload segments, HCX internal ranges; all private clouds in the region; Cloud Router learned route limit) |

## Notes

- A peering configuration establishes the intent to connect to another VPC network; the networks are not connected until each has a peering configuration for the other. For a network in a different project, complete the peering in both projects: switch to the project of the VPC, return to VMware Engine VPC Network Peerings, choose to peer a VMware Engine network in another project, then specify the project ID and VMware Engine network name.
- Caution (source): when you connect multiple VPC networks to the same private cloud, ensure no overlap with subnet address ranges or published routes from NSX; otherwise you might see unexpected behaviors, including the inability to connect to your VMware Engine private clouds.
- Source inconsistency: this page says at most 250 unique advertised routes; the (Legacy) set-up-private-connections page says 100, and the manage-subnets page says 100. All are kept as written.
- Left out: the API blocks for the two-VMware-Engine-network peering (its `peer_network` value is `projects/PROJECT_ID/global/networks/vmwareEngineNetworks/VMWARE_NETWORK_ID_2`, which looks inconsistent with the first example), edit and describe, and the Console steps. Edit changes only the description.
- Adapted from the official docs: the `gcloud vmware network-peerings` `create`, `list`, `update` and `describe` examples had no `--location`; the gcloud 593.0.0 help defaults the location to `global` ("set location as 'global' (default)"), and `--location=global` is written out to name it explicitly. The REST examples on this page also address peerings under `locations/global`.
- The source writes the query parameter as `network_peering_id`; the Discovery document names it `networkPeeringId`.
- Generic VPC network peering, Cloud VPN and Interconnect content belongs to `gcp-networking`.
- Source: https://docs.cloud.google.com/vmware-engine/docs/networking/peer-vpc-network (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [vmware-engine-network.md](./vmware-engine-network.md)
- [setup-private-service-access.md](./setup-private-service-access.md)
- [connect-to-onpremises.md](./connect-to-onpremises.md)
