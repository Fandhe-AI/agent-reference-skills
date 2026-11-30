---
source: https://docs.cloud.google.com/vmware-engine/docs/networking/howto-manage-subnets
---

# Configure and manage subnets

VMware Engine has three types of subnets: workload subnets (NSX network segments), service subnets (`userDefined`, created automatically with the private cloud) and management subnets (read-only). This page also covers the first-subnet quickstart (DHCP profile, segment, Tier-0 prefix list).

## Signature / Usage

### Edit a service subnet (gcloud)

Adapted (not in the official docs): removed the backticks around `IP_ADDRESS` (bash would run it as a command substitution).

```bash
gcloud vmware private-clouds subnets update SUBNET_NAME \
  --private-cloud=PRIVATE_CLOUD_ID \
  --location=ZONE \
  --ip-cidr-range=IP_ADDRESS
```

### Edit a service subnet (API)

Adapted (not in the official docs): added the `\` line continuation after the headers so the URL is part of the same `curl` command.

```bash
curl -sSL -XPATCH -H "Authorization: Bearer $(gcloud auth print-access-token)" -H "Content-Type: application/json; charset=utf-8" \
 "https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/ZONE/privateClouds/PRIVATE_CLOUD_ID/subnets/SUBNET_NAME?update_mask=ip_cidr_range" -d '{
    "ip_cidr_range": "IP_ADDRESS"
 }'
```

### List and describe

```bash
gcloud vmware private-clouds subnets list \
  --private-cloud=PRIVATE_CLOUD_ID \
  --location=ZONE
```

```bash
gcloud vmware private-clouds subnets describe SUBNET_NAME \
  --private-cloud=PRIVATE_CLOUD_ID \
  --location=ZONE
```

### Workload segments in NSX Manager (quickstart)

- Open NSX Manager from the private cloud details page (Management appliances URL); it can only be reached from a VM on the management network with DNS resolution for NSX Manager, not from the Console. Use the generated credentials, or your identity source credentials if NSX uses one.
- DHCP: in NSX go to Networking > DHCP, click Add DHCP Profile, enter a name, choose Profile type DHCP server, give the Server IP address range and Save. NSX also supports DHCP relay.
- Segment: Networking > Segments > Add Segment; set the name, Connected Gateway Tier1, Transport zone `TZ-OVERLAY | Overlay`, and Subnets with `.1` as the last octet (for example `10.12.2.1/24`); Set DHCP Config (type Segment DHCP Server, the profile, DHCP Ranges), Apply, Save. The segment can then be selected in vCenter.
- Prefix list for Tier-0 static route redistribution: Tier-0 Gateways > Routing > IP Prefix List; first deny the default route (`0.0.0.0/0` Deny), then allow all traffic (`any` Permit), as the source's best practices require (see Notes); then attach it as the Out Filter (Route Filter) of both BGP neighbors.

## Options / Props

### Service subnets

| Item | Value |
| --- | --- |
| Names | `service-1`, `service-2`, `service-3`, `service-4`, `service-5` |
| CIDR | None allocated at creation; you specify a non-overlapping CIDR range and prefix; the first usable address becomes the gateway |

### Distributed port group for a service subnet

| Setting | Value |
| --- | --- |
| Port binding | static binding |
| Port allocation | elastic |
| Number of ports | 120 |
| VLAN type | VLAN |
| VLAN ID | The subnet ID in the subnets section of the VMware Engine interface |

### Routing limits

| Limit | Value |
| --- | --- |
| Unique routes advertised per region from VMware Engine to the VPC network using private services access | 100 (this page, workload subnets); 250 (quickstart section of the source) |

## Notes

- Network segments created in NSX Manager aren't visible in VMware Engine. NSX gateway and distributed firewall rules don't apply to service subnets; traffic across a service subnet exits the ESXi host directly into Google Cloud networking.
- Modifying an existing service subnet CIDR may cause network availability disruption for VMs attached to it. Management subnets are read-only.
- Create a Distributed Port Group (Datacenter-dvs > New Distributed Port Group) to connect a VM to a service subnet.
- Source inconsistency: the workload-subnets text says "at most **100** unique routes"; the quickstart text says "at most **250** unique routes" (HCX internal ranges, NSX segments and management ranges, all private clouds in the region, Cloud Router learned route limit). Both kept.
- Best practices (source): avoid overlapping subnets; VMware Engine redistributes connected Tier-1 segment routes within Tier-0 using BGP; when redistributing static routes on Tier-0, deny the default route `0.0.0.0/0` then allow all traffic using a prefix list attached to both BGP neighbors, because VMware Engine already configures a default route on Tier-0 pointing at the underlying infrastructure.
- Source inconsistency: the quickstart text says "it's crucial to first deny the default route (`0.0.0.0/0`) and then allow all traffic using a prefix list to prevent routing loops", while its prefix-list steps add the `any` prefix with **Permit** first and then `0.0.0.0/0` with **Deny**. The summary above follows the "first deny ... then allow" order of the best-practices text.
- NSX RBAC requires VMware Identity Manager (vIDM); contact Cloud Customer Care.
- The source writes the query parameter as `update_mask`; the Discovery document names it `updateMask`.
- Corrected from the official docs: the source wrote ``--ip-cidr-range=`IP_ADDRESS` `` and split the `curl` command across two lines without `\`. The describe API request in the source uses `REGION` where the other requests use `ZONE`; kept out of the page. The source also shows the Console steps, the list API request, and `gcloud config` / access-token / Python setup; omitted.
- Source: https://docs.cloud.google.com/vmware-engine/docs/networking/howto-manage-subnets and https://docs.cloud.google.com/vmware-engine/docs/quickstart-network-segment (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [network-policies.md](./network-policies.md)
- [allocate-external-ip.md](./allocate-external-ip.md)
