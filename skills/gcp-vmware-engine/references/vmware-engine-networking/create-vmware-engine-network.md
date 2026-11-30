---
source: https://docs.cloud.google.com/vmware-engine/docs/networking/howto-create-vmware-engine-network
---

# Create a VMware Engine network

Create a Standard VMware Engine network with the console, gcloud CLI or API. Multiple networks isolate private clouds and define distinct VPC network peerings. Connections to and from private clouds follow a separately defined network policy.

## Signature / Usage

### Create (gcloud)

Adapted (not in the official docs): `--location=global` is added to name the location explicitly (the gcloud 593.0.0 help defaults it to `global`).

```bash
gcloud vmware networks create NETWORK_ID \
  --location=global \
  --type=STANDARD \
  --description="DESCRIPTION"
```

```bash
gcloud vmware networks list \
  --location=global
```

### Create (API)

Adapted (not in the official docs): `NETWORKD_ID` corrected to `NETWORK_ID` (the placeholder list names `NETWORK_ID`), and the enum value `"standard"` written `"STANDARD"` (the `VmwareEngineNetwork.type` enum values in the v1 Discovery document are `TYPE_UNSPECIFIED`, `LEGACY`, `STANDARD`).

```text
POST "https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/global/vmwareEngineNetworks?vmware_engine_network_id=NETWORK_ID"

'{
  "type": "STANDARD",
  "description": "DESCRIPTION"
}'
```

Adapted (not in the official docs): the source writes the list request as `projects//locations/global/vmwareEngineNetworks`; the project ID is filled in as `PROJECT_ID`.

```text
GET https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/global/vmwareEngineNetworks
```

### Update the description

Adapted (not in the official docs): `--location=global` is added to name the location explicitly (the gcloud 593.0.0 help defaults it to `global`).

```bash
gcloud vmware networks update NETWORK_ID \
  --location=global \
  --description='DESCRIPTION'
```

Adapted (not in the official docs): `--location=global` is added to name the location explicitly (the gcloud 593.0.0 help defaults it to `global`).

```bash
gcloud vmware networks describe NETWORK_ID \
  --location=global
```

```text
PATCH "https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/vmwareEngineNetworks/NETWORK_ID?update_mask=description"

'{
  "description":"DESCRIPTION"
}'
```

## Options / Props

| Field | Description |
| --- | --- |
| Name | Permanent unique identifier of the VMware Engine network |
| Description | Additional information shown on the network details page |
| Network type | Network type identifier used to support networking use cases and standard private cloud deployments |
| Region | Legacy networks: the region where the network has connectivity. Standard networks: always `global` |
| `LOCATION` (update) | `global` for standard networks or the region for legacy networks |

## Notes

- Projects created before November 2023 have Legacy VMware Engine networks that Google created automatically; these steps apply only to standard networks.
- Adapted from the official docs: the source wrote `"type": "standard"` in the create body (the gcloud help for `gcloud vmware networks create --type` also lists `STANDARD` and `LEGACY`), `?vmware_engine_network_id=NETWORKD_ID` and `GET https://vmwareengine.googleapis.com/v1/projects//locations/global/vmwareEngineNetworks`.
- The source also shows the Console steps, `gcloud config set` defaults, access-token setup and Python (`pip install google-cloud-vmwareengine`, ADC) setup, and the Console update steps; they are omitted.
- The source writes the query parameters as `vmware_engine_network_id` and `update_mask`; the Discovery document names them `vmwareEngineNetworkId` and `updateMask`.
- Adapted from the official docs: the `gcloud vmware networks` `create`, `update` and `describe` examples had no `--location`; the gcloud 593.0.0 help defaults the location to `global` ("set location as 'global' (default)"), and `--location=global` is written out to name it explicitly. These steps apply only to standard networks, which are always `global`.
- Source: https://docs.cloud.google.com/vmware-engine/docs/networking/howto-create-vmware-engine-network (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [vmware-engine-network.md](./vmware-engine-network.md)
- [peer-vpc-network.md](./peer-vpc-network.md)
- [network-policies.md](./network-policies.md)
