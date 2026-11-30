---
source: https://docs.cloud.google.com/vmware-engine/docs/private-clouds/howto-create-stretched-private-cloud
---

# Create a stretched private cloud

A stretched private cloud is stretched across two data zones and a witness zone, all within the same Google Cloud region, and is fault tolerant to zone-level failures. It uses vSphere and vSAN stretched clusters; all clusters of a stretched private cloud, including the primary cluster, are stretched clusters.

## Signature / Usage

### Create with gcloud

```bash
gcloud vmware private-clouds create PRIVATE_CLOUD_ID \
  --description="DESCRIPTION" \
  --location="REGION" \
  --cluster="CLUSTER_ID" \
  --node-type-config=type=standard-72,count="NODE_COUNT" \
  --management-range="MANAGEMENT_RANGE" \
  --vmware-engine-network="NETWORK_ID" \
  --preferred-zone=projects/PROJECT_ID/locations/PREFERRED_ZONE \
  --secondary-zone=projects/PROJECT_ID/locations/SECONDARY_ZONE \
  --type=STRETCHED
```

- `NODE_COUNT`: the total number of nodes in the cluster, an even number.
- `MANAGEMENT_RANGE`: the IP address and range, for example `192.168.1.0/23`.

### Confirm the creation

```bash
gcloud vmware private-clouds list \
  --location=REGION
```

### Create with the API

Adapted (not in the official docs): the official block was `POST "https://.../privateClouds?private_cloud_id=PRIVATE_CLOUD_ID"` followed by a separate `-d '{...}'` line, which is not a runnable request; it is written as a `curl` command with the Discovery query parameter name `privateCloudId`, and `projects//locations/REGION/vmwareEngineNetworks/NETWORK_ID` is completed to `projects/PROJECT_ID/locations/global/vmwareEngineNetworks/NETWORK_ID` (a standard VMware Engine network is global; the private cloud path keeps the region).

```bash
curl -X POST -H "Authorization: Bearer TOKEN" -H "Content-Type: application/json; charset=utf-8" \
  "https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/privateClouds?privateCloudId=PRIVATE_CLOUD_ID" \
  -d '{
    "network_config": {
      "vmware_engine_network": "projects/PROJECT_ID/locations/global/vmwareEngineNetworks/NETWORK_ID",
      "management_cidr": "MANAGEMENT_CIDR"
    },
    "management_cluster": {
      "cluster_id": "CLUSTER_ID",
      "node_type_configs": {
        "standard-72": {
          "node_count": "NODE_COUNT"
        }
      },
      "stretched_cluster_config": {
        "preferred_location": "projects/PROJECT_ID/locations/PREFERRED_ZONE",
        "secondary_location": "projects/PROJECT_ID/locations/SECONDARY_ZONE"
      }
    },
    "type": "STRETCHED"
  }'
```

## Options / Props

### Prerequisites

| Item | Requirement |
|---|---|
| vSphere/vSAN subnet CIDR | Unique range; minimum prefix `/24`, maximum prefix `/20` |
| Address space | Must not overlap any network that communicates with the private cloud (on-premises networks, VPC networks) |
| Cloud DNS global address resolution | Optional: enable the Cloud DNS API and complete Cloud DNS setup before you create the private cloud |
| Nodes per zone | Minimum of 3 nodes per zone (minimum of 6 nodes in the primary cluster) |
| Creation time | 30 minutes to 2 hours; you receive an email when provisioning is complete |

### Fields

| Field | Description |
|---|---|
| Name | Permanent unique identifier of the private cloud |
| Description | Additional information visible on the private cloud details page |
| Region | Geographical region where VMware Engine hosts your private cloud |
| Preferred Zone | The preferred single failure domain within a region |
| Secondary Zone | The secondary single failure domain within a region |
| Primary cluster name | Name of the initial vSphere cluster; the VMware management appliances run on it |
| Node type | Hardware configuration of nodes in your primary cluster |
| Nodes | Number of nodes in your primary cluster, minimum of 6 nodes |
| VMware Engine network | Network resource that handles private cloud connections according to a network policy |
| Management IP address range | Used for vCenter Server, NSX Manager, ESXi hosts and other infrastructure; not used for workload VMs; must not overlap your VPC network or any network you connect the private cloud to |

## Notes

- Source: https://docs.cloud.google.com/vmware-engine/docs/private-clouds/howto-create-stretched-private-cloud (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Once a stretched private cloud is created, it cannot be converted back to a standard private cloud, and you cannot convert an existing private cloud to a stretched private cloud.
- If creation fails with `error Stretched private cloud creation is not allowed in projects without the gcp.requiresPhysicalZoneSeparation organizational policy constraint`, reach out to your account or support team before creating the stretched cluster for a new organization.
- Corrected from the official docs: the API request was written `POST "https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/privateClouds?private_cloud_id=PRIVATE_CLOUD_ID"` with `"vmware_engine_network": "projects//locations/REGION/vmwareEngineNetworks/NETWORK_ID"`.
- Source inconsistency: the source's network path uses the private cloud's `locations/REGION`. The create-network page (https://docs.cloud.google.com/vmware-engine/docs/networking/howto-create-vmware-engine-network, retrieved 2026-11-30) says the network location is "either `global` for standard networks or the region for legacy networks", and the standard private cloud page uses `projects/PROJECT_ID/locations/global/vmwareEngineNetworks/NETWORK_NAME` (`create-private-cloud.md` in the vmware-engine-private-clouds category); the Discovery document (`NetworkConfig.vmwareEngineNetwork`) gives the generic `projects/{project}/locations/{location}/vmwareEngineNetworks/{vmware_engine_network_id}`. The body above uses `locations/global` for the standard network; a legacy network would be `projects/PROJECT_ID/locations/REGION/vmwareEngineNetworks/REGION-default`.
- The source writes the node type as `standard-72` in the commands; the node types, generations and regions that support stretched private clouds are in `vmware-engine-overview-concepts` (`node-types.md`, `high-availability.md`). Creating a private cloud is billed while it runs: try it in a disposable project first.
- The source also shows the Console steps, and repeats the optional `GET .../privateClouds/PRIVATE_CLOUD_ID` request twice to list details.
- The Console form's "Customize Cores" toggle refers to the custom core counts described in the concepts category.
- Distance: Cloud DNS is in `gcp-networking`.

## Related

- [manage-stretched-private-cloud.md](./manage-stretched-private-cloud.md)
- [access-management.md](./access-management.md)
