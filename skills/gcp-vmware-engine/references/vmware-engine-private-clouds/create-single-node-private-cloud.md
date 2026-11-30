---
source: https://docs.cloud.google.com/vmware-engine/docs/private-clouds/howto-create-single-node-private-cloud
---

# Create a VMware Engine single node private cloud

A single node private cloud contains only one node and one cluster. It is meant for non-production use such as pilots and proof-of-concept evaluations, and expires after 60 days. You can expand a single node private cloud to three nodes at any time to convert it to a standard private cloud. Create a VMware Engine network first if you have not done so already.

## Signature / Usage

### gcloud

```bash
gcloud vmware locations list
```

Adapted (not in the official docs): the source has `--description= ""` and `type=standard-72, count=1` with spaces, which the shell splits into separate words; the spaces are removed. `--vmware-engine-network="REGION"` is written `--vmware-engine-network="NETWORK_ID"`.

```bash
gcloud vmware private-clouds create PRIVATE_CLOUD_ID \
   --description="" \
   --location=ZONE \
   --cluster="CLUSTER_ID" \
   --node-type-config=type=standard-72,count=1 \
   --management-range=IP_ADDRESS \
   --vmware-engine-network="NETWORK_ID" \
   --type=TIME_LIMITED
```

```text
Create in progress for private cloud [projects/PROJECT_ID/locations/ZONE/operations/OPERATION_ID].
```

```bash
gcloud vmware operations describe OPERATION_ID \
   --location=ZONE
```

```bash
gcloud vmware private-clouds list \
   --location=ZONE
```

```text
NAME                  PROJECT       LOCATION  CREATE_TIME STATE         VCENTER_FQDN
PRIVATE_CLOUD_ID      PROJECT_ID    ZONE      2023-03-01T13:08:21.507Z  CREATING VCENTER_FQDN
```

```bash
gcloud vmware private-clouds describe PRIVATE_CLOUD_ID \
   --location=ZONE
```

Adapted (not in the official docs): the credentials commands take the private cloud with `--private-cloud=` (gcloud 593.0.0 help), not as a positional argument.

```bash
gcloud vmware private-clouds vcenter credentials describe \
   --private-cloud=PRIVATE_CLOUD_ID \
   --location=ZONE
```

```bash
gcloud vmware private-clouds nsx credentials describe \
   --private-cloud=PRIVATE_CLOUD_ID \
   --location=ZONE
```

### REST

Adapted (not in the official docs): the query parameter `private_cloud_id` is written `privateCloudId`, its name in the Discovery document.

```text
POST https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/ZONE/privateClouds?privateCloudId=PRIVATE_CLOUD_ID

{
 "description": "my private cloud",
 "network_config": {
   "vmware_engine_network": "projects/PROJECT_ID/locations/REGION/vmwareEngineNetworks/REGION-default",
   "management_cidr": "192.168.0.0/24"
 },
 "management_cluster": {
   "cluster_id": "CLUSTER_ID",
   "node_type_configs": {
     "standard-72": {
       "node_count": 1
     }
   }
 },
 "type": "TIME_LIMITED"
}
```

```text
GET https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/ZONE/privateClouds/PRIVATE_CLOUD_ID
```

```text
GET https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/ZONE/privateClouds/PRIVATE_CLOUD_ID:showVcenterCredentials
```

```text
GET https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/ZONE/privateClouds/PRIVATE_CLOUD_ID:showNsxCredentials
```

## Notes

- Single node private clouds are for non-production use; the create call above uses `--type=TIME_LIMITED` and the source says the private cloud "expires after 60 days". The source says it takes approximately 30 minutes to 2 hours for the private cloud to become available. Standard private clouds (three or more nodes) are in [create-private-cloud.md](./create-private-cloud.md); the conceptual page is `overview.md` in the vmware-engine-overview-concepts category.
- Source inconsistency: the source says "To create a single node private cloud, which expires after 60 days"; the private cloud concepts page (https://docs.cloud.google.com/vmware-engine/docs/concepts-private-cloud) says "VMware Engine permits single-node private clouds without a time limit." The Discovery document (`vmwareengine` v1, `PrivateCloud.type` = `TIME_LIMITED`) describes a "Time limited private cloud" that "Will be deleted after defined period of time".
- Corrected from the official docs: the gcloud example passed `--vmware-engine-network="REGION"`; the gcloud help (`gcloud vmware private-clouds create`, gcloud 593.0.0) describes `--vmware-engine-network=VMWARE_ENGINE_NETWORK` as "Resource ID of the VMware Engine network attached to the private cloud", so the value is the network ID (`NETWORK_ID`, the ID of the VMware Engine network created beforehand), not a region. The REST body's `projects/PROJECT_ID/locations/REGION/vmwareEngineNetworks/REGION-default` is the legacy network form; a standard network is `projects/PROJECT_ID/locations/global/vmwareEngineNetworks/NETWORK_ID` (the create-network page, https://docs.cloud.google.com/vmware-engine/docs/networking/howto-create-vmware-engine-network, says "either `global` for standard networks or the region for legacy networks").
- Single node, node type and region conditions (ve1 / ve2) are as in the source: the example uses `standard-72`.
- The source also shows the Console steps, the `gcloud config set` / access-token setup, and Python setup (`pip install google-cloud-vmwareengine`, ADC).
- Corrected from the official docs: gcloud `--description= ""`, `type=standard-72, count=1`, and `vcenter credentials describe PRIVATE_CLOUD_ID` (positional). Two REST blocks that the source labels `POST` for an operation lookup and a private cloud listing (a stray opening quote, and `POST` for read operations) are left out; use the `GET` form of the operations and privateClouds methods from [create-private-cloud.md](./create-private-cloud.md).
- Adapted from the official docs: the REST example wrote the query parameter `private_cloud_id`; the v1 Discovery document names it `privateCloudId`. The snake_case body fields are kept as the source writes them (proto3 JSON accepts both spellings in bodies).
- Credential commands return sign-in secrets; handle the output as secrets. Try these steps in a disposable project first (billed while the private cloud exists).
- Source: https://docs.cloud.google.com/vmware-engine/docs/private-clouds/howto-create-single-node-private-cloud (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-private-cloud.md](./create-private-cloud.md)
- [manage-private-cloud.md](./manage-private-cloud.md)
