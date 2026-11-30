---
source: https://docs.cloud.google.com/vmware-engine/docs/networking/howto-private-cloud-management-dns
---

# Configure Management DNS for private clouds

How to list, create, delete, update and describe a private cloud's management DNS zone bindings. The private cloud's VMware Engine network is bound to the management DNS zone automatically at private cloud creation, and so are networks peered to that VMware Engine network; automatic bindings have resource names of the form `auto-bind-xxxxxx`. A VPC network or a VMware Engine network can be bound to the management DNS zone.

## Signature / Usage

### List bindings

```bash
gcloud vmware private-clouds management-dns-zone-bindings list \
  --private-cloud=PRIVATE_CLOUD_ID \
  --location=ZONE
```

```text
  GET "https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/ZONE/privateClouds/PRIVATE_CLOUD_ID/managementDnsZoneBindings"
```

### Create a binding

Bind a VPC network:

```bash
gcloud vmware private-clouds management-dns-zone-bindings create DNS_ZONE_BINDING_ID \
  --private-cloud=PRIVATE_CLOUD_ID \
  --location=ZONE \
  --vpc-network=projects/VPC_PROJECT_ID/global/networks/VPC_NETWORK
```

Bind a VMware Engine network:

```bash
gcloud vmware private-clouds management-dns-zone-bindings create DNS_ZONE_BINDING_ID \
  --private-cloud=PRIVATE_CLOUD_ID \
  --location=ZONE \
  --vmware-engine-network=projects/PROJECT_ID/locations/global/vmwareEngineNetworks/NETWORK_ID
```

API requests (POST):

```text
POST "https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/ZONE/privateClouds/PRIVATE_CLOUD_ID/managementDnsZoneBindings?management_dns_zone_binding_id=DNS_ZONE_BINDING_ID" -d '{
     "vpc_network": "projects/VPC_PROJECT_ID/global/networks/VPC_NETWORK"
}'
```

Adapted (not in the official docs): the source sends `"vmware_engine_network" : "NETWORK_ID"`; the API takes the full resource name `projects/PROJECT_ID/locations/global/vmwareEngineNetworks/NETWORK_ID`, as in the gcloud example above.

```text
POST "https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/ZONE/privateClouds/PRIVATE_CLOUD_ID/managementDnsZoneBindings?management_dns_zone_binding_id=DNS_ZONE_BINDING_ID" -d '{
  "vmware_engine_network" : "projects/PROJECT_ID/locations/global/vmwareEngineNetworks/NETWORK_ID"
}'
```

### Delete a binding

Find the `DNS_ZONE_BINDING_ID` of the VPC or VMware Engine network in the list first.

```bash
gcloud vmware private-clouds management-dns-zone-bindings delete DNS_ZONE_BINDING_ID \
  --private-cloud=PRIVATE_CLOUD_ID \
  --location=ZONE
```

```text
DELETE "https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/ZONE/privateClouds/PRIVATE_CLOUD_ID/managementDnsZoneBindings/DNS_ZONE_BINDING_ID"
```

### Edit the description of a binding

```bash
gcloud vmware private-clouds management-dns-zone-bindings update DNS_ZONE_BINDING_ID \
  --private-cloud=PRIVATE_CLOUD_ID \
  --location=ZONE \
  --description="DESCRIPTION"
```

Adapted (not in the official docs): the source writes the query as `?update_mask_description`; the Discovery document defines the query parameter `updateMask` (`?updateMask=description`).

```text
     PATCH "https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/ZONE/privateClouds/PRIVATE_CLOUD_ID/managementDnsZoneBindings/DNS_ZONE_BINDING_ID?updateMask=description" -d '{
        "description": "DESCRIPTION"
     }'
```

### Describe a binding

```bash
gcloud vmware private-clouds management-dns-zone-bindings describe DNS_ZONE_BINDING_ID \
  --private-cloud=PRIVATE_CLOUD_ID \
  --location=ZONE
```

```text
GET "https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/ZONE/privateClouds/PRIVATE_CLOUD_ID/managementDnsZoneBindings/DNS_ZONE_BINDING_ID"
```

## Options / Props

| Placeholder | Description |
|-------------|-------------|
| `PROJECT_ID` | Project of the private cloud (for the VMware Engine network binding, the project of the network) |
| `ZONE` | Zone of the private cloud |
| `PRIVATE_CLOUD_ID` | Private cloud name |
| `DNS_ZONE_BINDING_ID` | DNS zone binding ID |
| `VPC_PROJECT_ID` / `VPC_NETWORK` | Project and name of the VPC network to bind |
| `NETWORK_ID` | ID of the VMware Engine network to bind (used in the full resource name `projects/PROJECT_ID/locations/global/vmwareEngineNetworks/NETWORK_ID`) |

## Notes

- Source: https://docs.cloud.google.com/vmware-engine/docs/networking/howto-private-cloud-management-dns (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- gcloud 593.0.0 also has `management-dns-zone-bindings repair`; the twin does not cover it.
- Corrected from the official docs: `?update_mask_description` (the Discovery parameter is `updateMask`). The create requests keep the source's `management_dns_zone_binding_id` query name and snake_case body fields (Discovery names the parameter `managementDnsZoneBindingId`).
- Corrected from the official docs: `"vmware_engine_network" : "NETWORK_ID"` in the REST create body for a VMware Engine network. The Discovery document (`vmwareengine` v1, `ManagementDnsZoneBinding.vmwareEngineNetwork`) says "Specify the name in the following form for VMware engine network: `projects/{project}/locations/global/vmwareEngineNetworks/{vmware_engine_network_id}`", and the source's own gcloud example passes `--vmware-engine-network=projects/PROJECT_ID/locations/global/vmwareEngineNetworks/NETWORK_ID`.
- Deleting a binding removes name resolution of management appliances from that network; try it in a disposable project first.
- Cloud DNS itself is covered by `gcp-networking`. See https://docs.cloud.google.com/vmware-engine/docs/private-clouds/howto-manage-private-cloud for managing private cloud resources.

## Related

- [dns-on-premises.md](./dns-on-premises.md)
- [create-dns-bindings.md](./create-dns-bindings.md)
