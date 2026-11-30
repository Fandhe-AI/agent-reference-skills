---
source: https://docs.cloud.google.com/vmware-engine/docs/private-clouds/howto-manage-private-cloud
---

# Manage private cloud resources and activity

After you create a private cloud you can view its details, add or remove nodes, add clusters (optionally with a custom core count), migrate the VMware management VMs to another cluster, delete clusters, and list or describe nodes. Each private cloud contains one or more clusters, and each cluster contains nodes that correspond to ESXi hosts. You can manage private clouds with the Google Cloud console, the Google Cloud CLI, or the API. Terraform does not support management VM migration; after a migration, reconcile the Terraform configuration and state as described below (the source's wider statement about Terraform is quoted in Notes). Adjustments to clusters assign VMware Engine node quota for your project.

## Signature / Usage

### Add nodes to an existing cluster

```bash
gcloud vmware private-clouds clusters list \
--private-cloud=PRIVATE_CLOUD_ID \
--location=ZONE
```

```bash
gcloud vmware private-clouds clusters update CLUSTER_ID \
--location=ZONE \
--private-cloud=PRIVATE_CLOUD_ID \
--update-nodes-config=type=NODE_TYPE,count=NODE_COUNT
```

Adapted (not in the official docs): the update mask `node_type_configs.*.node_count` is written in lowerCamelCase, `nodeTypeConfigs.*.nodeCount`.

```bash
curl -L -X PATCH -H "Authorization: Bearer TOKEN" \
-H "Content-Type: application/json" \
"https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/ZONE/privateClouds/PRIVATE_CLOUD_ID/clusters/CLUSTER_ID?updateMask=nodeTypeConfigs.*.nodeCount" \
-d '{
"nodeTypeConfigs": {
  "standard-72" : {
    "nodeCount": NODE_COUNT
  }
}
}'
```

### Add a cluster

```bash
gcloud vmware private-clouds clusters create CLUSTER_ID \
   --location=ZONE \
   --private-cloud=PRIVATE_CLOUD_ID \
   --node-type-config=type=NODE_TYPE,count=NODE_COUNT
```

### Create a cluster with a custom core count

```bash
gcloud vmware private-clouds clusters create CLUSTER_ID \
  --location=ZONE \
  --private-cloud=PRIVATE_CLOUD_ID \
  --node-type-config=type=standard-72,count=NODE_COUNT,custom-core-count=CORE_COUNT
```

```bash
curl -L -X POST -H "Authorization: Bearer TOKEN" -H "Content-Type: application/json" \
"https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/ZONE/privateClouds/PRIVATE_CLOUD_ID/clusters?clusterId=CLUSTER_ID" \
-d '{
      "nodeTypeConfigs": {
      "standard-72": {
        "nodeCount": NODE_COUNT,
        "customCoreCount": CORE_COUNT
        }
    }
}'
```

### Migrate management VMs to a workload cluster

```bash
gcloud vmware private-clouds migrate-management-vms PRIVATE_CLOUD_ID \
  --location=LOCATION \
  --cluster=CLUSTER_ID
```

```bash
curl -L -X POST -H "Authorization: Bearer TOKEN" \
-H "Content-Type: application/json" \
"https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/privateClouds/PRIVATE_CLOUD_ID:migrateManagementVms" \
-d '{
  "clusterId": "CLUSTER_ID"
}'
```

### Reconcile Terraform after the migration

```text
resource "google_vmwareengine_cluster" "your_data_cluster_name" {
  # ... other configuration ...
  lifecycle {
    prevent_destroy = true
  }
}
```

```bash
terraform state rm google_vmwareengine_cluster.DATA_CLUSTER_RESOURCE_NAME
```

```bash
terraform import google_vmwareengine_cluster.DATA_CLUSTER_RESOURCE_NAME projects/PROJECT_ID/locations/LOCATION/privateClouds/PRIVATE_CLOUD_ID/clusters/CLUSTER_ID
```

### Remove a node (one at a time)

```bash
gcloud vmware private-clouds clusters update CLUSTER_ID \
  --location=ZONE \
  --private-cloud=PRIVATE_CLOUD_ID \
  --update-nodes-config=type=NODE_TYPE,count=NODE_COUNT
```

### Delete a cluster (requires a Privileged Access Manager grant)

```bash
gcloud vmware private-clouds clusters delete CLUSTER_ID \
   --location=ZONE \
   --private-cloud=PRIVATE_CLOUD_ID
```

### List and describe nodes

Adapted (not in the official docs): the source writes `clusters node list` and `--project=PROJECT_ID\` without a space; gcloud 593.0.0 help names the group `nodes` (`gcloud vmware private-clouds clusters nodes list`).

```bash
gcloud vmware private-clouds clusters nodes list \
 --project=PROJECT_ID \
 --location=ZONE \
 --private-cloud=PRIVATE_CLOUD_ID \
 --cluster=CLUSTER_ID
```

Adapted (not in the official docs): the source writes `--project=PROJECT_ID\` without a space before the line continuation; the space is restored so the shell does not join it with the next flag.

```bash
gcloud vmware private-clouds clusters nodes describe NODE_NAME \
 --project=PROJECT_ID \
 --location=ZONE \
 --private-cloud=PRIVATE_CLOUD_ID \
 --cluster=CLUSTER_ID
```

## Options / Props

### Restrictions when migrating management VMs

| Condition | Source statement |
|-----------|------------------|
| Prerequisite | At least two clusters in the private cloud; the destination must be a workload cluster |
| Cluster state | Destination workload cluster and source management cluster must both be `ACTIVE` |
| Node types | You can't migrate from a cluster that uses `ve2` nodes (such as `ve2-standard-128`) to a cluster that uses `ve1-standard-72` nodes |
| Capacity | Destination needs enough unreserved CPU and memory; total cluster utilization (including the migrated VMs) shouldn't exceed 80% |
| Alerts | No active vCenter alerts for the destination (cluster and datastore level); NSX BGP sessions must be `ESTABLISHED` |
| Location | `LOCATION` is the zone for Standard and the region for Stretched Private Cloud |

### Restrictions when removing nodes

| Restriction |
|-------------|
| The vSphere cluster must have at least three nodes; you can't remove nodes from a three-node cluster |
| Only one node can be removed per request (console, gcloud CLI, or API) |
| Total storage consumed can't exceed total capacity after removal |
| You can't delete the private cloud's initial cluster |
| If vSphere DRS rules (affinity / anti-affinity) apply to all nodes of a cluster, nodes can't be removed until the rules are deleted |

## Notes

- Each new cluster must have at least three nodes. Autoscale settings for a cluster are in [autoscale.md](./autoscale.md); capacity reservations in [manage-capacity-allocations.md](./manage-capacity-allocations.md).
- Management VM migration: during the migration don't operate on management appliances or deploy new workload VMs (treat them as read-only); you might see a few seconds of network downtime, so migrate during a maintenance window. The operation turns the target workload cluster into the management cluster and the source becomes a workload cluster.
- Source inconsistency: the source's note says "Google Cloud VMware Engine does not support Terraform for provisioning or managing resources.", while the same page manages `google_vmwareengine_cluster` with Terraform (`terraform state rm` / `terraform import`) and limits the unsupported case to "Terraform doesn't support management VM migration."; the enterprise blueprint (see `vmware-engine-blueprint.md`) deploys a private cloud with Terraform code. This page therefore states only the management VM migration case.
- Terraform: "Terraform doesn't support management VM migration." Perform the migration out-of-band, then reconcile configuration and state. Source warning: "If you don't follow these reconciliation steps, you might accidentally delete your cluster." Remove the `lifecycle` block after reconciliation; `name` in the data cluster resource maps to `cluster_id` in `management_cluster`; keep `parent` in `google_vmwareengine_cluster`; remove `datastore_mount_config` if the former data cluster has NFS datastores (they stay active, manage them out-of-band); don't move `stretched_cluster_config`. Finish with `terraform plan` showing 0 additions, 0 changes, 0 destructions. The Terraform fence is `text` because the source block elides `# ... other configuration ...`.
- Removing nodes: when shrinking a cluster (for example five to four nodes), vCenter doesn't adjust the vSphere HA Admission Control failover level (Host Failures Cluster Tolerates), which reserves a larger share of resources unless changed manually. vSAN resynchronization can take a few hours.
- Deleting a cluster is irreversible ("irrevocably deleting"): a Privileged Access Manager entitlement granting a role with `vmwareengine.clusters.delete` (for example `roles/vmwareengine.vmwareenginePrivilegedUser`) is required, a requester and an approver are separate, and a grant for cluster deletion is valid for at most one hour. Back up systems and data before deleting; try destructive steps in a disposable project first.
- Console-only sections (summary page, IP Plan version lookup, subnets, activity logs, vSphere management network) are summarized: the **IP Plan version** field on the private cloud page shows version 1.0 or 2.0 (private clouds created after November 2022 use 2.0); the **Subnets** tab lists management subnets; activity is in Logs Viewer.
- Omitted blocks: the `gcloud config set` / access-token / Python setup, the Python client functions for listing, resizing, creating, deleting clusters, the REST list-clusters, create-cluster, remove-node and delete-cluster `curl` requests (same shape as the shown ones), and the REST list / describe node `GET` requests. The source also shows the Console steps.
- Corrected from the official docs: `clusters node list` → `clusters nodes list` (and the missing space in `--project=PROJECT_ID\`). The `<var>` markup in the delete placeholders is dropped.
- Adapted from the official docs: the update request used `?updateMask=node_type_configs.*.node_count` (snake_case paths); the Discovery document gives `updateMask` the `google-fieldmask` format, whose JSON form uses lowerCamelCase field names (`Cluster.nodeTypeConfigs`, `NodeTypeConfig.nodeCount`).
- Source: https://docs.cloud.google.com/vmware-engine/docs/private-clouds/howto-manage-private-cloud (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Distance line: Privileged Access Manager and IAM roles are in `gcp-foundation` / `gcp-security`; Terraform on Google Cloud is in `gcp-iac`.

## Related

- [create-private-cloud.md](./create-private-cloud.md)
- [autoscale.md](./autoscale.md)
- [manage-capacity-allocations.md](./manage-capacity-allocations.md)
