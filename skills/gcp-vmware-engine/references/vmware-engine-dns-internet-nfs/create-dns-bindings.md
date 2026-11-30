---
source: https://docs.cloud.google.com/vmware-engine/docs/networking/howto-create-dns-bindings
---

# Configure DNS bindings

DNS bindings for Standard VMware Engine networks let VMware workloads use the Cloud DNS server that each private cloud deploys for management appliance resolution. Cloud DNS and DNS bindings are available only for Standard VMware Engine networks; for Legacy VMware Engine networks see "Create DNS forwarding rules" (https://docs.cloud.google.com/vmware-engine/docs/networking/howto-legacy-conditional-dns-forwarding). DNS bindings can be configured only with the `gcloud` tool or the API, not the Console.

Steps: (1) get the IP address of the private cloud's DNS server, (2) grant DNS bind permission to a user principal so it can bind to the intranet VPC, (3) configure DNS for the VMware workloads or the NSX segment DHCP DNS setting.

## Signature / Usage

### Get the private cloud DNS server IP

The source also shows the Console steps (Summary page, Private Cloud DNS servers).

```bash
 gcloud vmware private-clouds describe PRIVATE_CLOUD_ID \
  --project=PROJECT_ID \
  --location=REGION
```

Adapted (not in the official docs): the source writes `privateCloud/` in the path; the resource collection is `privateClouds/`.

```bash
curl -X GET -H "Authorization: Bearer TOKEN"  -H "Content-Type: application/json; charset=utf-8" "https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/privateClouds/PRIVATE_CLOUD_ID"
```

### Grant, revoke and describe DNS bind permission

The `grant` command must be run in a project with an existing VMware Engine network. The principal is the email of the user who binds the private DNS zone to the intranet VPC.

```bash
gcloud vmware dns-bind-permission grant \
  --user=USER \
  --project=PROJECT_ID
```

```bash
curl -X POST -H "Authorization: Bearer TOKEN"  -H "Content-Type: application/json; charset=utf-8" https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/global/dnsBindPermission:grant -d '
{
"principal": {
  "user": "USER"
}
}'
```

```bash
gcloud vmware dns-bind-permission revoke \
  --user=USER \
  --project=PROJECT_ID
```

```bash
curl -X POST -H "Authorization: Bearer TOKEN"  -H "Content-Type: application/json; charset=utf-8" https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/global/dnsBindPermission:revoke -d '
{
"principal": {
  "user": "USER"
}
}'
```

```bash
gcloud vmware dns-bind-permission describe \
--project=PROJECT_ID
```

```bash
curl -X GET -H "Authorization: Bearer TOKEN"  -H "Content-Type: application/json; charset=utf-8" https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/global/dnsBindPermission
```

### Locate the intranet VPC URL

In the Console: VMware Engine networks page, Action, Copy Intranet VPC network URL.

```bash
gcloud vmware networks describe VMWARE_ENGINE_NETWORK \
--project=PROJECT_ID
```

Adapted (not in the official docs): the source writes `vmwarenEngineNetworks` in the path; the resource collection is `vmwareEngineNetworks`.

```bash
curl -X GET -H "Authorization: Bearer TOKEN"  -H "Content-Type: application/json; charset=utf-8" https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/global/vmwareEngineNetworks/NETWORK_ID
```

### Bind a Cloud DNS zone to the intranet VPC (DNS peering)

Add a DNS peering to the VMware Engine network intranet VPC into your normal Cloud DNS zone management for each zone.

```bash
gcloud dns managed-zones create peering-DOMAIN  \
--dns-name="DOMAIN" \
--visibility="private" \
--networks="INTRANET_VPC_URL" \
--target-project="PROJECT_ID" \
--target-network="EXISTING_VPC" \
--description="DESCRIPTION"
```

### Example DNS bindings

Authoritative:

```bash
gcloud dns managed-zones create zone1 \
  --dns-name="zone1.example.com." \
  --visibility="private" \
  --description="DESCRIPTION" \
  --networks="EXISTING_VPC"
```

Conditional forwarding:

```bash
gcloud dns managed-zones create zone1 \
  --description="DESCRIPTION" \
  --dns-name="zone1.example.com." \
  --visibility="private" \
  --networks=EXISTING_VPC \
  --forwarding-targets="DNS_SERVER_IP1","DNS_SERVER_IP2"
```

Google API private (the `peering-googleapis` zone as in the peering example above, plus these records):

```bash
gcloud dns record-sets create private.googleapis.com. \
  --zone="googleapis" \
  --type="A" \
  --ttl="300" \
  --rrdatas="199.36.153.8,199.36.153.9,199.36.153.10,199.36.153.11"
```

Adapted (not in the official docs): `*.googleapis.com.` is quoted so the shell does not expand the `*`.

```bash
gcloud dns record-sets create "*.googleapis.com." \
  --zone="googleapis" \
  --type="CNAME" \
  --ttl="300" \
  --rrdatas="private.googleapis.com."
```

## Options / Props

| Placeholder | Description |
|-------------|-------------|
| `USER` | Email of the user who binds the private DNS zone with the intranet VPC, for example `example1@gmail.com` |
| `INTRANET_VPC_URL` | Intranet VPC URL of the VMware Engine network |
| `EXISTING_VPC` | URL of the existing VPC network the `DOMAIN` is already bound to |
| `DOMAIN` | Domain to extend, for example `zone1.example.com` |
| `REGION` | Region of the private cloud; for a stretched private cloud, the zone |

## Notes

- Source: https://docs.cloud.google.com/vmware-engine/docs/networking/howto-create-dns-bindings (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- VMware Engine uses Cloud DNS DNS peering (https://docs.cloud.google.com/dns/docs/zones/peering-zones) for this resolution. The private cloud DNS server is a Cloud DNS server used for all management appliance resolution.
- `gcloud vmware dns-bind-permission grant` also accepts `--service-account` instead of `--user` (gcloud 593.0.0 help; exactly one of the two is required).
- Corrected from the official docs: `privateCloud/` (should be `privateClouds/`), `vmwarenEngineNetworks` (should be `vmwareEngineNetworks`), and the unquoted `*.googleapis.com.` record name.
- Left out: the source's Cloud DNS API request (`managedZones` POST) because its JSON body is unquoted and cannot be repaired from the twin alone; the "Forwarding All" and "Google API Restricted" example bindings (same shape as the ones shown; the restricted variant uses `restricted.googleapis.com.` with `199.36.153.4` to `199.36.153.7`); the Python library setup.
- The source's API examples for revoke list the `USER` placeholder as "the email of the user for whom you want to revoke permissions" under the grant request; the grant request grants.
- Granting bind permission lets that principal bind zones to the intranet VPC; grant it to the minimum set of users and revoke after use.
- Generic Cloud DNS zones (peering, forwarding, record sets) are covered by `gcp-networking`; this page only shows how they combine with VMware Engine.

## Related

- [private-cloud-management-dns.md](./private-cloud-management-dns.md)
- [dns-on-premises.md](./dns-on-premises.md)
