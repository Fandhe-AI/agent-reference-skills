---
source: https://docs.cloud.google.com/vmware-engine/docs/private-clouds/howto-manage-stretched-private-cloud
---

# Manage a stretched private cloud: expand, add a cluster, shrink

Each stretched private cloud contains one or more clusters stretched across two Google Cloud zones; each cluster contains nodes that correspond to ESXi hosts. Adjustments to clusters assign VMware Engine node quota of your Google Cloud project; see Quotas and limits at https://docs.cloud.google.com/vmware-engine/quotas to increase it.

## Signature / Usage

### Expand or shrink a stretched cluster (nodes per zone)

The same command expands (higher count) or shrinks (lower count) a cluster. `NODE_COUNT` is the new total number of nodes in the cluster, an even number; expanding by two nodes adds one node to the primary site and one to the secondary site, and shrinking must be done in increments of two.

```bash
gcloud vmware private-clouds clusters update CLUSTER_ID \
  --location="REGION" \
  --project="PROJECT_ID" \
  --private-cloud=PRIVATE_CLOUD_ID \
  --update-nodes-config=type=standard-72,count="NODE_COUNT"
```

Adapted (not in the official docs): the official block was `PATCH "https://.../clusters/CLUSTER_ID"` followed by a separate `-d '{...}'` line, which is not a runnable request; it is written as a `curl` command, and the `updateMask` query parameter that the Discovery document marks as required for `clusters.patch` is added.

```bash
curl -X PATCH -H "Authorization: Bearer TOKEN" -H "Content-Type: application/json; charset=utf-8" \
  "https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/privateClouds/PRIVATE_CLOUD_ID/clusters/CLUSTER_ID?updateMask=nodeTypeConfigs" \
  -d '{
    "node_type_configs": {
      "standard-72": {
        "node_count": "NODE_COUNT"
      }
    }
  }'
```

### Add a cluster

The added cluster is stretched across the same two data zones as specified when the stretched private cloud was created.

Adapted (not in the official docs): added `--location="REGION"` (the location of the stretched private cloud, as in the update example) so the parent private cloud does not depend on a gcloud property.

```bash
gcloud vmware private-clouds clusters create CLUSTER_ID \
  --location="REGION" \
  --private-cloud=PRIVATE_CLOUD_ID \
  --node-type-config=type=standard-72,count="NODE_COUNT"
```

Adapted (not in the official docs): the official block was `POST ".../privateClouds/PRIVATE_CLOUD_ID/clusters/CLUSTER_ID" -d '{...}'`; the Discovery document defines cluster creation on `v1/{+parent}/clusters` with the cluster ID in the `clusterId` query parameter.

```bash
curl -X POST -H "Authorization: Bearer TOKEN" -H "Content-Type: application/json; charset=utf-8" \
  "https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/privateClouds/PRIVATE_CLOUD_ID/clusters?clusterId=CLUSTER_ID" \
  -d '{
    "node_type_configs": {
      "standard-72": {
        "node_count": "NODE_COUNT"
      }
    }
  }'
```

## Options / Props

### Private cloud summary actions

| Action | Description |
|---|---|
| Launch vSphere Client | Access the vCenter for this stretched private cloud |
| Expand | Add a minimum of two nodes (or multiples of two) to an existing cluster, or create a new cluster |
| Shrink nodes | Remove nodes |
| Delete the private cloud | Deletes the VMs, vCenter configuration and data; back up all systems and data first |
| Change vSphere privileges | Elevate privileges for a particular task |
| Copy IP addresses of DNS servers | List the DNS servers on the private cloud, for DNS forwarding from on-premises DNS servers |

### Shrink restrictions

| Restriction |
|---|
| You can't remove nodes from a cluster with six (6) nodes (three (3) per zone) |
| The total storage consumed can't exceed the total capacity after removing nodes from a cluster |
| You can't delete the first cluster that was created when the private cloud was created |

## Notes

- Source: https://docs.cloud.google.com/vmware-engine/docs/private-clouds/howto-manage-stretched-private-cloud (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Expansion is limited by the overall node limits of a stretched private cloud (see `vmware-engine-overview-concepts`). Google configures the vSAN disk groups, VMware High Availability and DRS settings for a new cluster.
- Shrinking requires vSAN resynchronization and can take a few hours, depending on the data. Removing nodes and deleting clusters is destructive and billed or released per node: try it in a disposable project first.
- Adapted from the official docs: the API examples were written `PATCH "https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/privateClouds/PRIVATE_CLOUD_ID/clusters/CLUSTER_ID"` and `POST ".../clusters/CLUSTER_ID"`, each followed by a separate `-d '{...}'` line; they are written as `curl` commands, the PATCH URL gets `?updateMask=nodeTypeConfigs`, and the POST goes to `.../clusters?clusterId=CLUSTER_ID` (Discovery `clusters.create` on `v1/{+parent}/clusters`). The shrink gcloud and `PATCH` examples are the same as the expand ones with a lower `NODE_COUNT`, so they are not repeated.
- Adapted from the official docs: the add-cluster example was `gcloud vmware private-clouds clusters create CLUSTER_ID --private-cloud=PRIVATE_CLOUD_ID --node-type-config=...` without `--location`; the gcloud 593.0.0 help otherwise reads the location from gcloud properties, so `--location="REGION"` is added.
- The source also shows the Console steps (Adjust nodes, Add Cluster, Remove nodes with "Remove one node per zone" or "Delete the whole cluster"), and describes the Subnets tab (management and HCX subnets), the Go to Logs Viewer activity view and the vSphere Management Network tab.
- Deprecated: the "Change vSphere privileges" row ("Elevate your privileges ...") is kept as in the source. The release notes (https://docs.cloud.google.com/vmware-engine/docs/release-notes, November 14, 2023, retrieved 2026-11-30) say "Elevate privilege option is no longer available. You can sign in using one of the solution users to perform elevated privileges actions."; see [elevate-privilege.md](./elevate-privilege.md).
- Distance: Cloud DNS forwarding is in `gcp-networking`; Cloud Logging is in `gcp-observability`.

## Related

- [create-stretched-private-cloud.md](./create-stretched-private-cloud.md)
- [delete-private-cloud.md](./delete-private-cloud.md)
- [elevate-privilege.md](./elevate-privilege.md)
