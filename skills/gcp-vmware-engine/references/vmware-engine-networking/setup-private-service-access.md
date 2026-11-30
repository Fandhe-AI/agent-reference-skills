---
source: https://docs.cloud.google.com/vmware-engine/docs/networking/howto-setup-private-service-access
---

# (Legacy) Set up private connections

Private services access is a private connection between your VPC network and networks in VMware Engine. It is required only for legacy networks; standard networks do not need private services access. The private connection can be created before or after the private cloud.

## Signature / Usage

Create a private connection with connection type `PRIVATE_SERVICE_ACCESS` and routing mode `GLOBAL` (or `REGIONAL`).

Adapted (not in the official docs): added the missing space before the `\` after `--location=REGION` and after `--service-project=SERVICE_NETWORKING_TENANT_PROJECT` (without it the continuation joins the value and the next flag).

```bash
gcloud vmware private-connections create PRIVATE_CONNECTION_ID \
  --location=REGION \
  --description="" \
  --vmware-engine-network=NETWORK_ID \
  --service-project=SERVICE_NETWORKING_TENANT_PROJECT \
  --type=PRIVATE_SERVICE_ACCESS \
  --routing-mode=MODE
```

```bash
gcloud vmware private-connections list \
    --location=REGION
```

### Create (API)

Adapted (not in the official docs): closed the `vmware_engine_network` string and added the comma after it; the source left the string unterminated.

```text
POST "https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/privateConnections?private_connection_id=PRIVATE_CONNECTION_ID"

'{
  "description": "My first private connection",
  "vmware_engine_network":
"projects/PROJECT_ID/locations/REGION/vmwareEngineNetworks/NETWORK_ID",
  "type": "PRIVATE_SERVICE_ACCESS",
  "routing_mode": "MODE",
  "service_network":
"projects/SERVICE_NETWORKING_TENANT_PROJECT/global/networks/SERVICE_NETWORK"
}'
```

### Edit, describe, list routes

```bash
gcloud vmware private-connections update PRIVATE_CONNECTION_ID \
   --location=REGION \
   --description=DESCRIPTION \
   --routing-mode=MODE
```

```bash
gcloud vmware private-connections describe PRIVATE_CONNECTION_ID \
    --location=REGION
```

```bash
gcloud vmware private-connections routes list \
    --private-connection=PRIVATE_CONNECTION_ID \
    --location=REGION
```

Adapted (not in the official docs): removed the space after the comma in `update_mask=description, routing_mode`; a field mask is a comma-separated list of paths without spaces.

```text
PATCH "https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/privateConnections/PRIVATE_CONNECTION_ID?update_mask=description,routing_mode"

'{
  "description": "Updated description for the private connection",
  "routing_mode": "MODE"
}'
```

```text
GET "https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/privateConnections/PRIVATE_CONNECTION_ID/peeringRoutes"
```

## Options / Props

| Item | Value |
| --- | --- |
| Required role on the project | Compute > Network Admin |
| `--type` | `PRIVATE_SERVICE_ACCESS` |
| `MODE` | `GLOBAL` or `REGIONAL` (changeable after creation; the Console recommends global routing mode in most cases) |
| `REGION` | Must match the VMware Engine network region |
| `SERVICE_NETWORKING_TENANT_PROJECT` | The `PEER_PROJECT` of the peering `servicenetworking-googleapis-com` (Console: Peered project ID) |
| `service_network` (API) | Full name `projects/PROJECT_ID/global/networks/NETWORK_ID`; `gcloud` fills `--service-network` automatically |
| Peered VPC networks per region | 3 by default (includes the VPC peering used by the internet access network service); contact Cloud Customer Care to increase |
| Routes a private cloud can receive | 200 (Cloud Router custom route advertisements per BGP session limit) |
| Unique routes advertised per region to the VPC network | 100 (all private clouds in the region; Cloud Router learned route limit) |

## Notes

- Prerequisites: an existing VPC network; the Service Networking API activated; private services access configured in that VPC network, with address ranges allocated for the private service connection, private cloud management and workload network segments so there are no IP conflicts.
- IP uniqueness: VMware Engine ranges and VPC subnets can't use the same ranges; VMware Engine ranges can't fit inside a VPC subnet range (subnet routes must be most specific); connecting two or more VMware Engine networks to the same VPC network requires unique ranges per network, or NSX connectivity enabled for only one of the networks using the same ranges. Not following this might result in unreachable private clouds.
- Edit: the description can be updated with gcloud or the API; the routing mode can be switched between `GLOBAL` and `REGIONAL`. Routes received from one peered VPC network are not advertised to another VPC network peered to the same VMware Engine regional network.
- Deleting: after deleted private connections are no longer listed, delete the private connection in the console; doing this out of order can leave stale DNS entries in both projects. Try in a disposable project first.
- Corrected from the official docs: the source wrote `--location=REGION\` and `--service-project=SERVICE_NETWORKING_TENANT_PROJECT\` (no space before the backslash), and `"vmware_engine_network":\n"projects/PROJECT_ID/locations/REGION/vmwareEngineNetworks/NETWORK_ID` without the closing quote and comma.
- Source inconsistency: this page says "you can *advertise* at most **100** unique routes from VMware Engine to your VPC network using private services access"; the peer-vpc-network page says "you can *advertise* at most **250** unique routes". Both are kept.
- Corrected from the official docs: `?update_mask=description, routing_mode` (with a space after the comma) in the edit request. The Discovery document types `updateMask` of `privateConnections.patch` as `google-fieldmask`, and the external access rules page of the same docs writes a multi-field mask without spaces (`update_mask=action,ip_protocol,priority`). With the Discovery parameter name and lowerCamelCase paths the query is `?updateMask=description,routingMode`.
- The source writes the query parameters as `private_connection_id` and `update_mask`; the Discovery document names them `privateConnectionId` and `updateMask`.
- The edit-command placeholder list in the source also names `PROJECT_ID`, which the command does not use. The Console steps and the troubleshooting video link are omitted.
- The API body keeps the source's `projects/PROJECT_ID/locations/REGION/vmwareEngineNetworks/NETWORK_ID`, and the source says `REGION` "must match the VMware Engine network region". This matches the Discovery document (`vmwareengine` v1, `PrivateConnection.vmwareEngineNetwork`): "The relative resource name of Legacy VMware Engine network. Specify the name in the following form: `projects/{project}/locations/{location}/vmwareEngineNetworks/{vmware_engine_network_id}` where `{project}`, `{location}` will be same as specified in private connection resource name and `{vmware_engine_network_id}` will be in the form of `{location}`-default". Unlike the standard (global) networks on the other pages, the network here is the legacy regional one.
- Generic Cloud VPN / Interconnect / VPC content belongs to `gcp-networking`.
- Source: https://docs.cloud.google.com/vmware-engine/docs/networking/howto-setup-private-service-access (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [vmware-engine-network.md](./vmware-engine-network.md)
- [peer-vpc-network.md](./peer-vpc-network.md)
- [connect-to-onpremises.md](./connect-to-onpremises.md)
