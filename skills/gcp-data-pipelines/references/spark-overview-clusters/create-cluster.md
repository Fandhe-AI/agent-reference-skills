---
source: https://docs.cloud.google.com/managed-spark/docs/guides/create-cluster
---

# Create a Managed Service for Apache Spark cluster

How to create a cluster with the gcloud CLI, a YAML export/import, or the REST API, with the naming, region, connectivity and machine type requirements.

## Signature / Usage

### gcloud

```bash
gcloud dataproc clusters create CLUSTER_NAME \
    --region=REGION \
    --master-machine-type=MASTER_MACHINE_TYPE \
    --worker-machine-type=WORKER_MACHINE_TYPE
```

Specifying machine types is optional but recommended (for example `n4-standard-4`) for consistent cost and performance; otherwise default machine types are selected dynamically based on resource availability.

### Create a cluster with a YAML file

Export the configuration of an existing cluster:

```bash
gcloud dataproc clusters export EXISTING_CLUSTER_NAME \
    --region=REGION \
    --destination=cluster.yaml
```

Create a new cluster by importing it:

```bash
gcloud dataproc clusters import NEW_CLUSTER_NAME \
    --region=REGION \
    --source=cluster.yaml
```

### REST

HTTP method and URL:

```text
POST https://dataproc.googleapis.com/v1/projects/PROJECT/regions/REGION/clusters
```

Request JSON body (save as `request.json`):

Adapted (not in the official docs): the body uses the `dataproc` v1 Discovery field names (`projectId`, `clusterName`, `masterConfig`, `workerConfig`, `numInstances`, `machineTypeUri`, `imageUri`, `gceClusterConfig`, `zoneUri`) instead of the source's snake_case keys, which it mixes with camelCase `softwareConfig` (see Notes).

```json
{
  "projectId":"PROJECT",
  "clusterName":"CLUSTER_NAME",
  "config":{
    "masterConfig":{
      "numInstances":1,
      "machineTypeUri":"MASTER_MACHINE_TYPE",
      "imageUri":""
    },
    "softwareConfig": {
      "imageVersion": "",
      "properties": {},
      "optionalComponents": []
    },
    "workerConfig":{
      "numInstances":2,
      "machineTypeUri":"WORKER_MACHINE_TYPE",
      "imageUri":""
    },
    "gceClusterConfig":{
      "zoneUri":"ZONE"
    }
  }
}
```

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://dataproc.googleapis.com/v1/projects/PROJECT/regions/REGION/clusters"
```

## Options / Props

### Log4j-affected image versions

| Image version | log4j version | Customer guidance |
|---|---|---|
| 2.0.29, 1.5.55, and 1.4.79, or later of each | log4j.2.17.1 | Advised |
| 2.0.28, 1.5.54, and 1.4.78 | log4j.2.17.0 | Advised |
| 2.0.27, 1.5.53, and 1.4.77 | log4j.2.16.0 | Strongly recommended |
| 2.0.26, 1.5.52, and 1.4.76, or earlier of each | Older version | Discontinue use |

## Notes

- Requirements: the cluster name must start with a lowercase letter followed by up to 51 lowercase letters, numbers and hyphens, and cannot end with a hyphen. You must specify a Compute Engine region (for example `us-east1` or `europe-west1`), which isolates cluster resources such as VM instances and cluster metadata stored in Cloud Storage; `gcloud compute regions list` lists regions. Master and worker VMs require full internal IP networking cross connectivity, which the `default` VPC network provides. A machine type is optional but recommended; without it machine types are selected dynamically based on resource availability, which can vary cost and performance. Flexible VMs (a list of acceptable machine types) are recommended to mitigate resource unavailability.
- REST placeholders: `CLUSTER_NAME` (cluster name), `PROJECT` (Google Cloud project ID), `REGION` (an available Compute Engine region), `ZONE` (an optional zone within the region), `MASTER_MACHINE_TYPE` and `WORKER_MACHINE_TYPE` (recommended; for example `n4-standard-4`).
- Creation is blocked for image versions prior to 1.3.95, 1.4.77, 1.5.53 and 2.0.27 (Apache Log4j vulnerabilities), and for image versions 0.x, 1.0.x, 1.1.x and 1.2.x. Create clusters with the latest sub-minor image versions when possible.
- During export, cluster-specific fields (cluster name, output-only fields, automatically applied labels) are filtered; these are disallowed in the imported YAML file.
- The Google Cloud console create page offers "Equivalent command line" and "Equivalent REST" to generate the same request.
- A successful REST call returns a long-running operation (`ClusterOperationMetadata`, state `PENDING`). The source's sample response is not reproduced (it contains an invalid JSON fragment).
- The source also shows Console, Go, Java, Node.js and Python client library samples; they are omitted here.
- Naming: formerly Dataproc. The gcloud group, API host `dataproc.googleapis.com` and IAM roles keep the `dataproc` name.
- Source: https://docs.cloud.google.com/managed-spark/docs/guides/create-cluster (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the request body writes `project_id`, `cluster_name`, `master_config`, `worker_config`, `num_instances`, `machine_type_uri`, `image_uri`, `gce_cluster_config` and `zone_uri` next to camelCase `softwareConfig`, `imageVersion` and `optionalComponents`. The `dataproc` v1 Discovery document names these fields `projectId`, `clusterName`, `ClusterConfig.masterConfig` / `workerConfig` / `gceClusterConfig`, `InstanceGroupConfig.numInstances` / `machineTypeUri` / `imageUri` and `GceClusterConfig.zoneUri`; the body uses those names.

## Related

- [manage-cluster.md](./manage-cluster.md)
- [cluster-properties.md](./cluster-properties.md)
- [versioning-overview.md](./versioning-overview.md)
- [init-actions.md](./init-actions.md)
- [high-availability.md](./high-availability.md)
