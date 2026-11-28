---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/create-cluster
---

# Training cluster parameters

Parameter reference for the JSON cluster definition of a Managed Training Cluster: general and network settings, node pools, the `orchestrator_spec.slurm_spec` block, Slurm configuration maps, Resource Manager tags and the runtime service account. The templates and the deploy commands are in [training-clusters-create-cluster.md](./training-clusters-create-cluster.md).

## Signature / Usage

### Resource Manager tags

One tag with a numeric key and one tag with a namespaced key (a fragment of the cluster definition):

```text
"resource_manager_tags": {
  "tagKeys/TAG_KEY_ID": "tagValues/TAG_VALUE_ID",
  "PROJECT_ID/env": "prod"
}
```

## Notes

- General and network settings: `DISPLAY_NAME` is a unique name for the training cluster; it can only contain lowercase alphanumeric characters, must begin with a letter, and is limited to 10 characters. `PROJECT_ID`, `REGION` and `ZONE` are the project, region and zone of the cluster and its resources; `NETWORK` and `SUBNETWORK` are the VPC network and subnetwork used for the cluster's resources. `CLUSTER_ID` is a unique identifier for the cluster, also used as a prefix for naming related resources.
- Node pools (common): `ID` is a unique node pool identifier within the cluster (for example `login`, `a4`, `cpu`). `PROVISIONING_MODEL` is for example `ON_DEMAND`, `SPOT`, `RESERVATION` or `FLEX_START`. `MACHINE_TYPE` is for example `a3-highgpu-8g`, `a3-megagpu-8g`, `a3-ultragpu-8g` or `a4-highgpu-8g` (full list: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/compute-resources). `MIN_NODE_COUNT` must be the same as `MAX_NODE_COUNT`; for the login node pool, `MAX_NODE_COUNT` must be the same as `MIN_NODE_COUNT`. `ENABLE_PUBLIC_IPS` is a boolean that determines whether the login node has a public IP address. `BOOT_DISK_TYPE` (for example `pd-standard`, `pd-ssd`) and `BOOT_DISK_SIZE_GB` set the login node's boot disk. `LABELS` are key/value pairs that label the node pool.
- `node_image` (in a `node_pools` object): the VM image the pool's nodes boot from, as a full image or image family path (`projects/IMAGE_PROJECT/global/images/IMAGE` or `projects/IMAGE_PROJECT/global/images/family/IMAGE_FAMILY`). If omitted, the pool uses the current default image for its machine type, which advances over time; set it to keep the pool on a specific image. Changing a node pool's image recreates its nodes.
- Additional storage (in a `node_pools` object): `filestores` and `lustres` are lists of pre-existing Filestore / Lustre instances to mount on the node pool.
- Worker-specific settings: `ACCELERATOR_TYPE` supported values are `NVIDIA_H100_80GB`, `NVIDIA_H100_MEGA_80GB`, `NVIDIA_H200_141GB` and `NVIDIA_B200`; `ACCELERATOR_COUNT` is the number of accelerators per worker node. `RESERVATION_AFFINITY_TYPE` (`machine_spec.reservation_affinity.reservationAffinityType`) must be `SPECIFIC_RESERVATION`, the only supported value; then specify the reservation in `machine_spec.reservation_affinity.values` as `projects/PROJECT_ID/zones/ZONE/reservations/RESERVATION_NAME`. A reservation is required when the type is `SPECIFIC_RESERVATION`.
- Core Slurm and storage settings (`orchestrator_spec.slurm_spec`): `home_directory_storage` is the full resource name of the pre-existing Filestore instance mounted as `/home`; `login_node_pool_id` is the node pool used for login nodes; `partitions` is a list of partition objects, each requiring an `id` and a list of `node_pool_ids`; `default_partition_id` (optional) is the partition used when no partition is specified (for example `sbatch` without `--partition`); if unset, the first partition in the list becomes the default, so reordering the list changes the default. `controller_version` (optional) is the Slurm controller version: supported values `"26.05"` and `"25.05"`, default `"26.05"`; it can't be changed after you create a cluster.
- Advanced Slurm settings: `prolog_bash_scripts` / `epilog_bash_scripts` are lists of strings, each the full content of a Bash script executed before a job begins / after a job completes. `config`, `partitions[].config` and `node_sets` set Slurm parameters by name. `scheduling` and `accounting` are superseded: their fixed set of priority, preemption and accounting parameters can each be set by name in the cluster-scoped `config` map (`priority_type` as `"PriorityType"`, `preempt_mode` as `"PreemptMode"`); they still work for clusters that use them, but new clusters should use `config`.
- Slurm configuration maps: `config` holds cluster-scoped settings written as global `Key=Value` lines; `partitions[].config` adds pairs to that partition's `PartitionName=` line; `node_sets` is a list of objects with `node_pool_id` and `config`, added to the `NodeName=` line of that pool's nodes, with at most one entry per node pool, and the pool must be a compute pool, not the login pool.
- Keys are Slurm parameter names as SchedMD documents them, without matching case and ignoring underscores (`DefMemPerCPU`, `defmempercpu` and `def_mem_per_cpu` are the same). Values are written the way `slurm.conf` writes them, including comma-separated lists (`"PreemptMode": "SUSPEND,GANG"`) and composite values (`"SchedulerParameters": "bf_window=1440,bf_resolution=600"`); every value is literal `slurm.conf` text, so numbers are strings (`"priority_weight_age": 1000` becomes `"PriorityWeightAge": "1000"`).
- Each map supports a subset of the `slurm.conf` parameters valid for its record; for an unsupported parameter, reach out to your training clusters contact. An unsupported parameter or an illegal value is rejected at request time with an error naming the parameter; nothing is silently dropped. Refused: `HealthCheckProgram`, `HealthCheckInterval`, `HealthCheckNodeState` and `RequeueExit` (the service manages node health checking and job requeueing); `Prolog` and `Epilog` (use `prolog_bash_scripts` / `epilog_bash_scripts`); `slurmdbd.conf` parameters such as `StorageHost` and `PurgeJobAfter` (the accounting database is managed by the service); partition-scope `Default` (use `default_partition_id`).
- The cluster-scoped `config` map supersedes `scheduling` and `accounting`, so a cluster uses one or the other and a request that sets both is rejected. The partition- and node-scoped maps can be used alongside those fields.
- Resource Manager tags: the optional cluster-level `resource_manager_tags` map binds tags to every VM the cluster creates (login and worker nodes); tags stay on the VMs when nodes are replaced, reimaged or scaled, and can scope IAM Conditions and firewall policies. Keys use `tagKeys/TAG_KEY_ID` or `ORG_OR_PROJECT_ID/TAG_KEY_SHORT_NAME`; values use `tagValues/TAG_VALUE_ID` (numeric key) or `TAG_VALUE_SHORT_NAME` (namespaced key). A cluster can have up to 48 tags; tags apply only to VMs the cluster creates, not to networks or storage you attach. Changing `resource_manager_tags` on an existing cluster replaces its compute nodes and recreates its login nodes.
- To set or change tags you need `resourcemanager.tagValueBindings.create` on each tag value (for example through the Tag User role, `roles/resourcemanager.tagUser`) and `compute.instances.createTagBinding` on the cluster's project. The login nodes are created by a managed instance group that runs as the Google APIs service agent `PROJECT_NUMBER@cloudservices.gserviceaccount.com`; grant it the Tag User role on each tag value and a role with `compute.instances.createTagBinding` on the project, such as Compute Instance Admin (v1) (`roles/compute.instanceAdmin.v1`).
- Runtime (`runtime_spec`): `service_account` is the service account attached to the cluster's nodes; if unspecified, the Compute Engine default service account is used. It can't be updated after cluster creation. Caution from the source: the default service account might grant overly broad project-wide permissions such as `roles/editor` to any user or job on cluster nodes; create a dedicated user-managed service account in the same project with only the minimum required roles.
- The tags block is a fragment of the cluster definition (not a whole JSON document), so it is shown as `text`.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/create-cluster (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [training-clusters-create-cluster.md](./training-clusters-create-cluster.md)
- [training-clusters-get-started.md](./training-clusters-get-started.md)
