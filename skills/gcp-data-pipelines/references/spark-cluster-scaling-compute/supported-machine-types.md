---
source: https://docs.cloud.google.com/managed-spark/docs/concepts/compute/supported-machine-types
---

# Supported Machine Types

Managed Service for Apache Spark (formerly Dataproc) clusters run on Compute Engine instances and can use both predefined and custom machine types for master and worker nodes. Availability varies by region. This page lists supported families, custom machine type syntax (including extended memory) and ARM (C4A) clusters.

## Signature / Usage

### Create a cluster with custom machine types

`--master-machine-type` sets the machine type of the master VM (or master instances of an HA cluster); `--worker-machine-type` sets the worker machine type. `custom-6-23040` is 6 vCPUs and 22.5 GB (22.5 * 1024 = 23040).

Adapted (not in the official docs): the source used `/` as the line continuation (which is not a shell continuation) and ended with `other args`; replaced `/` with `\`, removed `other args` and added the required `--region=REGION` (as in the same page's ARM create command).

```bash
gcloud dataproc clusters create test-cluster \
    --region=REGION \
    --master-machine-type custom-6-23040 \
    --worker-machine-type custom-6-23040
```

REST: set `machineTypeUri` in `masterConfig` and/or `workerConfig` of a `clusters.create` request. The source's request line is `POST /v1/projects/my-project-id/regions/is-central1/clusters/` (see Notes on `is-central1`); request body:

```json
{
  "projectId": "my-project-id",
  "clusterName": "test-cluster",
  "config": {
    "configBucket": "",
    "gceClusterConfig": {
      "subnetworkUri": "default",
      "zoneUri": "us-central1-a"
    },
    "masterConfig": {
      "numInstances": 1,
      "machineTypeUri": "n1-highmem-4",
      "diskConfig": {
        "bootDiskSizeGb": 500,
        "numLocalSsds": 0
      }
    },
    "workerConfig": {
      "numInstances": 2,
      "machineTypeUri": "n1-highmem-4",
      "diskConfig": {
        "bootDiskSizeGb": 500,
        "numLocalSsds": 0
      }
    }
  }
}
```

### Custom machine types with extended memory

Add the `-ext` suffix to the machine type. 1 CPU and 50 GB memory (50 * 1024 = 51200) per node.

Adapted (not in the official docs): the source used `/` as the line continuation and ended with `other args`; replaced `/` with `\`, removed `other args` and added the required `--region=REGION` (as in the same page's ARM create command).

```bash
gcloud dataproc clusters create test-cluster \
    --region=REGION \
    --master-machine-type custom-1-51200-ext \
    --worker-machine-type custom-1-51200-ext
```

In REST, `"machineTypeUri": "custom-1-51200-ext"` in `masterConfig` / `workerConfig` (the source snippet used `...` elisions and is omitted).

### Create a cluster with an ARM machine type

```bash
gcloud dataproc clusters create cluster-name \
    --region=REGION \
    --image-version=2.1-ubuntu20-arm \
    --master-machine-type=c4a-standard-4 \
    --worker-machine-type=c4a-standard-4
```

REST `clusters.create` with the `c4a-standard-4` ARM machine type; the source's request line is `POST /v1/projects/my-project-id/regions/is-central1/clusters/`.

Adapted (not in the official docs): the source JSON had `**` emphasis markers and a trailing comma after `"bootDiskSizeGb": 500`, which is not valid JSON; both were removed.

```json
{
  "projectId": "my-project-id",
  "clusterName": "sample-cluster",
  "config": {
    "configBucket": "",
    "gceClusterConfig": {
      "subnetworkUri": "default",
      "zoneUri": "us-central1-a"
    },
    "masterConfig": {
      "numInstances": 1,
      "machineTypeUri": "c4a-standard-4",
      "diskConfig": {
        "bootDiskSizeGb": 500
      }
    },
    "workerConfig": {
      "numInstances": 2,
      "machineTypeUri": "c4a-standard-4",
      "diskConfig": {
        "bootDiskSizeGb": 500,
        "numLocalSsds": 0
      }
    },
    "softwareConfig": {
      "imageVersion": "2.1-ubuntu20-arm"
    }
  }
}
```

## Notes

- Source: https://docs.cloud.google.com/managed-spark/docs/concepts/compute/supported-machine-types (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Managed Service for Apache Spark was formerly Dataproc; the gcloud group stays `dataproc`.
- Corrected from the official docs: in the custom and extended-memory commands, the `/` line continuations (`gcloud dataproc clusters create test-cluster /`, `--master-machine-type custom-6-23040 /`, `--worker-machine-type custom-6-23040 /`) became `\`, the trailing `other args` line was removed, and `--region=REGION` was added (`gcloud dataproc clusters create (CLUSTER : --region=REGION)` in the gcloud 593.0.0 help).
- Corrected from the official docs: the ARM REST sample's `**"machineTypeUri": "c4a-standard-4"**,` markers and the trailing comma in `"bootDiskSizeGb": 500,` were removed.
- Supported predefined machine types (availability varies by region): general purpose N1, N2, N2D, E2, C3, C4, N4 and N4D; compute-optimized C2 and C2D; memory-optimized M1 and M2; ARM C4A. Custom machine types: N1, N2, N2D, E2, N4 and N4D series.
- Limitations: n1-standard-1 is not supported for 2.0+ images (not recommended for pre-2.0 images; use a machine type with higher memory). Shared-core machine types are not supported: E2 e2-micro, e2-small and e2-medium; N1 f1-micro and g1-small. Machine types need a minimum of 3.5GB (3584) memory. `hyperdisk-balanced` is selected as the boot-disk type if the machine type is C4, N4 or N4D.
- The master node can use a custom machine type different from the workers'. By default, secondary workers use the primary workers' machine type; with Flexible VMs you can instead set one or more ranked lists of machine types for secondary workers (`--secondary-worker-machine-types`, see [secondary-vms.md](./secondary-vms.md)).
- Source inconsistency: this page says "The machine type used by any secondary workers follow the settings for primary workers and cannot be separately set", while the secondary workers page says "By default, secondary workers use the machine type of the cluster's primary workers" and "Instead of using the default primary worker machine type for secondary workers, you can specify one or more ranked lists of machine types for secondary workers" (https://docs.cloud.google.com/managed-spark/docs/concepts/compute/secondary-vms, retrieved 2026-11-28). The gcloud 593.0.0 help for `gcloud dataproc clusters create` lists `--secondary-worker-machine-types=type=MACHINE_TYPE[,type=MACHINE_TYPE...][,rank=RANK]` ("Types of machines with optional rank for secondary workers to use").
- Extended memory: custom machine types can have extended memory beyond the 6.5GB per vCPU limit; there is no limit on extended memory per CPU, but there is a limit on the total extended memory per VM instance.
- ARM images: `2.1-ubuntu20-arm`, `2.2-ubuntu22-arm` and `2.3-ubuntu22-arm` (and later `-arm` suffix) images are compatible with the ARM chipset.
- Pricing: custom machine type pricing is based on the resources used; Managed Service for Apache Spark pricing is added to compute cost and is based on the total vCPUs in a cluster. See the pricing pages; prices are not copied.
- ARM requirements: the image must be ARM compatible; master, worker and secondary workers must use an ARM machine type compatible with the chosen image; ARM images support only pre-installed components and a limited set of optional components, and no initialization actions; features incompatible with ARM are unavailable (local SSDs are not supported by C4A). Lightning Engine with Native Query Execution (NQE) is supported on ARM machine types with `2.3-ubuntu22-arm` images.
- The source's REST request lines use the region `is-central1`, which looks like a typo for `us-central1` (the bodies use `"zoneUri": "us-central1-a"`); not confirmed in the official docs.
- The source also shows Console steps; omitted. The extended-memory REST snippet (with `...` elisions) is omitted.

## Related

- [persistent-disks.md](./persistent-disks.md)
- [secondary-vms.md](./secondary-vms.md)
- [scaling-clusters.md](./scaling-clusters.md)
