---
source: https://docs.cloud.google.com/vmware-engine/docs/networking/howto-dns-on-premises
---

# Configure on-premises DNS for management appliance access

How to let on-premises workstations resolve management appliance hostnames (vCenter Server, NSX Manager, HCX) of a private cloud, and how to let the management appliances resolve on-premises domains. Cloud DNS is recommended for standard VMware Engine networks, and for legacy networks with multiple private clouds. A legacy network with a single private cloud can instead point the on-premises DNS server at the private cloud DNS servers.

## Signature / Usage

### Resolve management appliances from on-premises with Cloud DNS

When a private cloud is linked to a standard VMware Engine network, Google creates a management DNS zone and populates it with the management appliance entries. If that network is VPC peered with a VPC network or another VMware Engine network, Google automatically creates a management DNS zone binding; you can also create one manually without VPC Network Peering. For legacy networks, creating a private connection to the VPC network automatically creates DNS peering.

1. Enable inbound DNS forwarding on the VPC network (https://docs.cloud.google.com/dns/docs/best-practices#use_dns_server_policies_to_allow_queries_from_on-premises).
2. Identify the DNS server addresses to use on-premises (https://docs.cloud.google.com/dns/docs/policies#list-in-entrypoints).
3. Create a conditional forwarder on the on-premises DNS server for `gve.goog` (below).

### Resolve on-premises domains from management appliances

Needed for HCX, Site Recovery Manager (SRM), Zerto, vSphere Replication or cross-vCenter vMotion. Available only for private clouds that use standard VMware Engine networks. Create a Cloud DNS forwarding zone (zone name such as `forward-to-onprem`, DNS name such as `onprem.example.com` or `.` for all queries, outbound forwarding to the on-premises DNS server IPs, networks = the VPC network with on-premises connectivity), then create a peering zone.

Grant bind permission (project owner, in the project with your VMware Engine network), then revoke it after the peering zone exists:

```bash
gcloud vmware dns-bind-permission grant --user=USER_EMAIL
```

```bash
gcloud vmware dns-bind-permission revoke --user=USER_EMAIL
```

Get the `INTRANET` network path (the `network` value of the `vpcNetworks` entry whose `type` is `INTRANET`, for example `projects/123456789012-tp/global/networks/intranet-abcde12345`):

Adapted (not in the official docs): `--location=global` is added to name the location explicitly (the gcloud 593.0.0 help defaults it to `global`).

```bash
gcloud vmware networks describe VMWARE_ENGINE_NETWORK_NAME \
  --location=global
```

Adapted (not in the official docs): the source uses `--peer-network="projects/FORWARDING_PROJECT_ID/global/networks/FORWARDING_VPC_NETWORK"`, which is not a flag of `gcloud dns managed-zones create`; the peering flags are `--target-project` and `--target-network` (as used on the DNS bindings page).

```bash
gcloud dns managed-zones create PEERING_ZONE_NAME \
    --description="PEERING_ZONE_DESCRIPTION" \
    --dns-name="DNS_NAME" \
    --visibility=private \
    --networks="INTRANET_NETWORK_PATH" \
    --target-project="FORWARDING_PROJECT_ID" \
    --target-network="FORWARDING_VPC_NETWORK"
```

### Resolve without Cloud DNS

Copy the private cloud's DNS server IPs (Console: Private clouds, Summary, DNS server IP), then use a stub zone or a conditional forwarder for `gve.goog`. With more than one private cloud, use the distinct zone `GUID.REGION.gve.goog`, such as `ab123456.australia-southeast1.gve.goog`.

BIND stub zone in `/etc/named.conf`:

```text
zone "gve.goog"
{
    type stub;
    masters { PC_DNS_IP_1; PC_DNS_IP_2; };
    file "gve.goog.db";
};
```

BIND conditional forwarder:

```text
zone "gve.goog" {
    type forward;
    forwarders { PC_DNS_IP_1; PC_DNS_IP_2; };
};
```

On a Microsoft Windows DNS server, create a stub zone (New zone, Stub zone, Forward lookup zone, zone name, then the private cloud DNS IPs) or add a conditional forwarder in DNS Manager (domain plus the private cloud DNS IPs).

## Options / Props

| Placeholder | Description |
|-------------|-------------|
| `USER_EMAIL` | Email of the user who creates the peering zone, for example `username@example.com` |
| `VMWARE_ENGINE_NETWORK_NAME` | Name of your VMware Engine network |
| `PEERING_ZONE_NAME` / `PEERING_ZONE_DESCRIPTION` | Name and description of the peering zone, for example `gcve-peering-zone` and `GCVE DNS peering` |
| `DNS_NAME` | The DNS name used for the forwarding zone |
| `INTRANET_NETWORK_PATH` | The `INTRANET` network path copied from the describe output |
| `FORWARDING_PROJECT_ID` / `FORWARDING_VPC_NETWORK` | Project and VPC network of the forwarding zone |
| `PC_DNS_IP_1` / `PC_DNS_IP_2` | IP addresses of the private cloud DNS servers |

## Notes

- Adapted from the official docs: the `gcloud vmware networks describe` example had no `--location`; the gcloud 593.0.0 help defaults the location to `global` ("set location as 'global' (default)"), and `--location=global` is written out to name it explicitly. A legacy VMware Engine network is regional (https://docs.cloud.google.com/vmware-engine/docs/networking/howto-create-vmware-engine-network, retrieved 2026-11-30) and takes its region instead.
- Source: https://docs.cloud.google.com/vmware-engine/docs/networking/howto-dns-on-premises (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- After a forwarding zone exists, Cloud DNS sends queries from `35.199.192.0/19`; allow UDP and TCP port 53 from `35.199.192.0/19` to the on-premises DNS servers in the on-premises firewall.
- Enable the Cloud DNS API in the project that connects to the on-premises network, and make sure a VPC network there reaches the on-premises DNS servers (for example Cloud VPN or Cloud Interconnect).
- Corrected from the official docs: `--peer-network="projects/.../global/networks/..."` replaced with `--target-project` / `--target-network` (the flag `--peer-network` is not listed in the `gcloud dns managed-zones create` page of `gcp-networking`).
- Permissive: bind permission lets the user bind zones to the intranet VPC; revoke it after creating the peering zone, as the source says.
- Cloud DNS forwarding / peering zones, Cloud VPN and Cloud Interconnect are covered by `gcp-networking`.

## Related

- [private-cloud-management-dns.md](./private-cloud-management-dns.md)
- [create-dns-bindings.md](./create-dns-bindings.md)
