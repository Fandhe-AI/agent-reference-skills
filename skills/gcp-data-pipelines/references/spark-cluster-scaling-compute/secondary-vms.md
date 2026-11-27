---
source: https://docs.cloud.google.com/managed-spark/docs/concepts/compute/secondary-vms
---

# Secondary Workers: Preemptible, Spot and Non-Preemptible VMs

Besides standard Compute Engine VMs used as "primary" workers, Managed Service for Apache Spark (formerly Dataproc) clusters can use `secondary` workers. Secondary workers are processing-only nodes (no data storage), so they scale compute without scaling storage. Three types exist: Spot VMs, standard preemptible VMs (the default secondary type) and non-preemptible VMs; Spot and non-preemptible can be mixed.

## Signature / Usage

### Create a cluster with secondary workers (gcloud)

Two standard preemptible (default type) secondary workers:

```bash
gcloud dataproc clusters create cluster1 \
    --num-secondary-workers=2 \
    --region=us-central1
```

Two Spot (preemptible) secondary workers:

```bash
gcloud dataproc clusters create cluster2 \
    --num-secondary-workers=2 \
    --secondary-worker-type=spot \
    --region=us-central1
```

Two non-preemptible secondary workers:

```bash
gcloud dataproc clusters create cluster3 \
    --num-secondary-workers=2 \
    --secondary-worker-type=non-preemptible \
    --region=us-central1
```

### Create with the REST API

`clusters.create`. Standard preemptible (default):

```text
POST https://dataproc.googleapis.com/v1/projects/project-id/regions/region/clusters
```

```json
{
  "clusterName": "cluster1",
  "config": {
    "secondaryWorkerConfig": {
      "numInstances": 2
    }
  }
}
```

Spot:

```text
POST https://dataproc.googleapis.com/v1/projects/project-id/regions/region/clusters
```

```json
{
  "clusterName": "cluster2",
  "config": {
    "secondaryWorkerConfig": {
      "numInstances": 2,
      "preemptibility": "SPOT"
    }
  }
}
```

Non-preemptible:

```text
POST https://dataproc.googleapis.com/v1/projects/project-id/regions/region/clusters
```

```json
{
  "clusterName": "cluster3",
  "config": {
    "secondaryWorkerConfig": {
      "numInstances": 2,
      "preemptibility": "NON_PREEMPTIBLE"
    }
  }
}
```

### Update or remove secondary workers

Four secondary workers (of the type set at creation):

```bash
gcloud dataproc clusters update example-cluster \
    --num-secondary-workers=4 \
    --region=us-central1
```

Remove all secondary workers:

```bash
gcloud dataproc clusters update example-cluster \
    --num-secondary-workers=0 \
    --region=us-central1
```

REST `clusters.patch`:

```text
PATCH /v1/projects/project-id/regions/region/clusters/cluster-name?updateMask=config.secondary_worker_config.num_instances
```

```json
{
  "config": {
    "secondaryWorkerConfig": {
      "numInstances": 4
    }
  }
}
```

### Find the managed instance group (troubleshooting)

```bash
gcloud dataproc clusters describe CLUSTER_NAME \
    --region=REGION \
    --format='value(config.secondaryWorkerConfig.managedGroupConfig.instanceGroupManagerName)'
```

Logging filter from the source: select the `Google Compute Engine Instance Group` resource type and filter on the group name, or filter on `resource.type="gce_instance_group"` and `resource.labels.instance_group_name=INSTANCE_GROUP_MANAGER_NAME`.

### Mix Spot with non-preemptible secondary workers

Adapted (not in the official docs): the trailing `OTHER_FLAGS_AS_NEEDED` placeholder line was removed (it would be passed to gcloud as a positional argument) and the preceding line's trailing `\` dropped; add further flags as needed.

```bash
gcloud dataproc clusters create CLUSTER_NAME \
    --project=PROJECT_ID \
    --region=REGION \
    --secondary-worker-type=spot \
    --num-secondary-workers=NUMBER_SECONDARY_WORKERS \
    --secondary-worker-standard-capacity-base=STANDARD_CAPACITY_BASE \
    --secondary-worker-standard-capacity-percent-above-base=STANDARD_CAPACITY_PERCENT_ABOVE_BASE
```

Adapted (not in the official docs): removed the `**` emphasis markers, added the missing comma after `STANDARD_CAPACITY_BASE` and changed `"spot"` to `"SPOT"` (the Dataproc v1 `preemptibility` enum value); the integer placeholders are kept as in the source, so the block is a `text` template.

```text
{
  "clusterName": "CLUSTER_NAME",
  "config": {
    "secondaryWorkerConfig": {
      "numInstances": 15,
      "preemptibility": "SPOT",
      "instanceFlexibilityPolicy": {
        "provisioningModelMix": {
          "standardCapacityBase": STANDARD_CAPACITY_BASE,
          "standardCapacityPercentAboveBase": STANDARD_CAPACITY_PERCENT_ABOVE_BASE
        }
      }
    }
  }
}
```

Mix combined with flexible VM shapes:

Adapted (not in the official docs): removed the trailing `...other flags as needed` line, which follows the last flag without a `\` continuation and would run as a separate shell command.

```bash
gcloud dataproc clusters create cluster-name \
    --project=project-id \
    --region=us-central1 \
    --secondary-worker-type=spot \
    --num-secondary-workers=15 \
    --secondary-worker-standard-capacity-base=5 \
    --secondary-worker-standard-capacity-percent-above-base=30 \
    --secondary-worker-machine-types="type=n2-standard-8,rank=0" \
    --secondary-worker-machine-types="type=e2-standard-8,type=t2d-standard-8,rank=1"
```

## Notes

- Source: https://docs.cloud.google.com/managed-spark/docs/concepts/compute/secondary-vms (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Managed Service for Apache Spark was formerly Dataproc; the gcloud group stays `dataproc`.
- Corrected from the official docs: in the mixed-VM JSON sample, `**"preemptibility": "spot"**,` became `"preemptibility": "SPOT",` (Discovery enum `PREEMPTIBILITY_UNSPECIFIED`, `NON_PREEMPTIBLE`, `PREEMPTIBLE`, `SPOT`), and `**"standardCapacityBase": STANDARD_CAPACITY_BASE**` lost its `**` markers and gained the missing comma. `standardCapacityBase` and `standardCapacityPercentAboveBase` are integers in the Discovery document; replace the placeholders with numbers (the source's worked example uses 15 workers, base 5, 30%).
- Adapted from the official docs: the trailing line `OTHER_FLAGS_AS_NEEDED` (an extra positional argument; `gcloud dataproc clusters create` takes only `NAME`) and the trailing line `...other flags as needed` were removed from the two mix gcloud commands.
- Secondary worker characteristics: machine type defaults to the primary workers' machine type, or one or more ranked lists of machine types (Flexible VMs). Boot disk defaults to the smaller of 1000GB or the primary worker boot disk size; it is used for local caching and is not available through HDFS. Override it with `--secondary-worker-boot-disk-size` at creation (the flag can be given even if the cluster has no secondary workers at creation).
- Zero-scale clusters can have secondary workers only; a standard cluster given only secondary workers gets two primary workers added.
- Secondary workers are managed by Managed Instance Groups (MIGs), which create VMs asynchronously, so they may not be provisioned when the create or update operation finishes.
- After creation you can change the number but not the type of secondary workers. To add secondary workers later, create the cluster with `0` secondary workers and set `secondary-worker-type` at creation.
- Label updates propagate to all preemptible secondary workers within 24 hours, not to existing non-preemptible secondary workers; workers added after the update get the new labels.
- Mix settings: secondary worker number is the total to provision; the secondary worker type must be `spot` when mixing; `standardCapacityBase` is the number of non-preemptible (standard) secondary workers, provisioned first; `standardCapacityPercentAboveBase` is the percent of the remaining workers filled with non-preemptible VMs, the rest are Spot. Example: 15 workers, base 5, 30% gives 8 non-preemptible (5 + 3) and 7 Spot.
- A Spot VM has no maximum lifetime; a standard preemptible VM has a 24-hour maximum. Both are reclaimed if Google Cloud needs them. For best results keep preemptible workers under 50% of all workers. Preemption can raise transient task failures; raise retry properties (see the autoscaling defaults) and consider Enhanced Flexibility Mode. Preemptible VMs do not always save cost; short-lived jobs suit them best.
- Mixing: the mix settings cannot be changed after cluster creation; scaling (autoscaling or manual) keeps the requested Spot-to-non-preemptible ratio; no scheduling preference is given to either type; Spot preemption timing is not controlled, the group can run at reduced capacity until Compute Engine reprovisions, and capacity is never added above the group's initial settings.
- Permission problems with the managed instance group are not reported in Managed Service for Apache Spark logs; failed workers appear without a green checkmark on the VM Instances tab of the Cluster details page. Check Logs Explorer for the group.
- Removing secondary workers or recreating clusters is disruptive: try in a disposable project first.
- The source also shows Console steps and the Dataproc API pointers; omitted. The zero-scale cluster link in the source points to the Dataproc docs path.

## Related

- [autoscaling.md](./autoscaling.md)
- [enhanced-flexibility-mode.md](./enhanced-flexibility-mode.md)
- [scaling-clusters.md](./scaling-clusters.md)
- [persistent-disks.md](./persistent-disks.md)
