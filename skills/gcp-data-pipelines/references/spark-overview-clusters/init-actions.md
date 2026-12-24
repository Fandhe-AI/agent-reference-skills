---
source: https://docs.cloud.google.com/managed-spark/docs/concepts/configuring-clusters/init-actions
---

# Initialization actions

Initialization actions are executables or scripts that run on all nodes of a cluster immediately after the cluster is set up, typically to install job dependencies such as Python packages. Specify them when creating a cluster.

## Signature / Usage

### Copy a public-bucket action to a versioned bucket folder

Adapted (not in the official docs): the variables are quoted (`"${VAR}"`) so that a value with spaces or glob characters stays one argument (see Notes).

```bash
REGION=COMPUTE_REGION
gcloud storage cp "gs://goog-dataproc-initialization-actions-${REGION}/cloud-sql-proxy/cloud-sql-proxy.sh" \
    gs://my-bucket/cloud-sql-proxy/v1.0/cloud-sql-proxy.sh
```

Then create the cluster referencing the copy:

```text
gcloud dataproc clusters create CLUSTER_NAME \
    --region=${REGION} \
    --initialization-actions=gs://my-bucket/cloud-sql-proxy/v1.0/cloud-sql-proxy.sh \
    ...other flags...
```

### gcloud CLI

```text
gcloud dataproc clusters create cluster-name \
    --region=${REGION} \
    --initialization-actions=Cloud Storage URI(s) (gs://bucket/...) \
    --initialization-action-timeout=timeout-value (default=10m) \
    ... other flags ...
```

### REST API

Specify scripts in the `ClusterConfig.initializationActions` array of a `clusters.create` request:

```text
POST /v1/projects/my-project-id/regions/us-central1/clusters/
```

```json
{
  "projectId": "my-project-id",
  "clusterName": "example-cluster",
  "config": {
    "configBucket": "",
    "gceClusterConfig": {
      "subnetworkUri": "default",
      "zoneUri": "us-central1-b"
    },
    "masterConfig": {
      "numInstances": 1,
      "machineTypeUri": "n1-standard-4",
      "diskConfig": {
        "bootDiskSizeGb": 500,
        "numLocalSsds": 0
      }
    },
    "workerConfig": {
      "numInstances": 2,
      "machineTypeUri": "n1-standard-4",
      "diskConfig": {
        "bootDiskSizeGb": 500,
        "numLocalSsds": 0
      }
    },
    "initializationActions": [
      {
        "executableFile": "gs://cloud-example-bucket/my-init-action.sh"
      }
    ]
  }
}
```

### Pass arguments with custom metadata

```text
gcloud dataproc clusters create cluster-name \
    --region=${REGION} \
    --initialization-actions=Cloud Storage URI(s) (gs://bucket/...) \
    --metadata=name1=value1,name2=value2... \
    ... other flags ...
```

Read the value inside the action:

```bash
var1=$(/usr/share/google/get_metadata_value attributes/name1)
```

### Node selection

Adapted (not in the official docs): `else if` without a second `fi` is not valid shell; changed to `elif`.

```text
ROLE=$(/usr/share/google/get_metadata_value attributes/dataproc-role)
if [[ "${ROLE}" == 'Master' ]]; then
  ... master specific actions ...
elif [[ "${ROLE}" == 'Driver' ]]; then
  ... driver specific actions ...
else
  ... worker specific actions ...
fi
```

### Stage binaries

Script stored at `gs://my-bucket/download-job-jar.sh`:

Adapted (not in the official docs): the script creates `/home/username` and copies the JAR to its full path `/home/username/sessionalize-logs-1.0.jar`, the `file:///home/username/...` path used by the later job (the source copies to the relative `home/username`; see Notes).

```bash
#!/bin/bash
ROLE=$(/usr/share/google/get_metadata_value attributes/dataproc-role)
if [[ "${ROLE}" == 'Master' ]]; then
  mkdir -p /home/username
  gcloud storage cp gs://my-bucket/jobs/sessionalize-logs-1.0.jar /home/username/sessionalize-logs-1.0.jar
fi
```

Adapted (not in the official docs): the variables are quoted (`"${VAR}"`) so that a value with spaces or glob characters stays one argument (see Notes).

```bash
gcloud dataproc clusters create my-dataproc-cluster \
    --region="${REGION}" \
    --initialization-actions=gs://my-bucket/download-job-jar.sh
```

Submitted jobs can use the pre-staged jar:

Adapted (not in the official docs): the variables are quoted (`"${VAR}"`) so that a value with spaces or glob characters stays one argument (see Notes).

```bash
gcloud dataproc jobs submit hadoop \
    --cluster=my-dataproc-cluster \
    --region="${REGION}" \
    --jar=file:///home/username/sessionalize-logs-1.0.jar
```

## Notes

- `--initialization-actions` takes one or more comma-separated Cloud Storage URIs of the executables or scripts; multiple consecutive "/" after the initial `gs://` (for example `gs://bucket/my//object//name`) are not supported.
- `--initialization-action-timeout` sets the timeout (default 10 minutes); an action not completed by then is cancelled. The console doesn't include the REST `executionTimeout` field or the `--initialization-action-timeout` flag.
- Use the `dataproc:dataproc.worker.custom.init.actions.mode` cluster property to run the initialization action on primary workers before the node manager and datanode daemons are started.
- Initialization processing, pre-2.0 images: master node actions don't start until HDFS is writeable (HDFS has exited safemode and at least two HDFS DataNodes have joined). If `dataproc:dataproc.worker.custom.init.actions.mode` is set to `RUN_BEFORE_SERVICES`, each worker runs its actions before it starts its HDFS datanode and YARN nodemanager daemons, which may increase cluster creation time.
- Initialization processing, 2.0+ images: master node actions may run before HDFS is writeable; for actions that stage files in HDFS or depend on HDFS-dependent services such as Ranger, set `dataproc.master.custom.init.actions.mode` to `RUN_AFTER_SERVICES` (only when necessary, because it can increase creation time; the default is `RUN_BEFORE_SERVICES`). On workers, `dataproc:dataproc.worker.custom.init.actions.mode` is set to `RUN_BEFORE_SERVICES` and cannot be passed at creation; master and worker actions run in parallel.
- Google does not support the samples at https://github.com/GoogleCloudDataproc/initialization-actions or in the regional `gs://goog-dataproc-initialization-actions-REGION` public buckets. Don't create production clusters that reference those buckets: they sync with GitHub changes and updates can break cluster creation.
- Actions run on each node in series during creation and on each node added by scaling or autoscaling. When updating, use a new (preferably version-named) folder; updating in place makes new nodes (for example from the autoscaler) run a different version than existing nodes, which can leave nodes inconsistent or broken.
- Actions run as `root` (no `sudo`); use absolute paths, a shebang line and Unix (LF) line endings. A non-zero exit code makes cluster creation report `ERROR`; debug via SSH, then delete and re-create the cluster.
- With internal IP addresses only, access to `github.com` fails unless routed through Cloud NAT or Cloud VPN; alternatively enable Private Google Access and put dependencies in Cloud Storage. Custom images can replace initialization actions.
- Recommendations: use metadata to detect node role, fork actions to a bucket for stability, add retries on internet downloads.
- Restarting a stopped cluster does not re-run initialization actions; they run only at creation or when nodes are added by scale-up (from https://docs.cloud.google.com/managed-spark/docs/guides/start-stop, retrieved 2026-11-28).
- Output is logged per instance in `/var/log/dataproc-initialization-script-X.log` (X is the zero-based index of the action).
- Several blocks contain `...` elisions or non-literal placeholders (`Cloud Storage URI(s) (gs://bucket/...)`), so they are shown as `text`. The REST sample's request line is in a `text` fence and its body in a `json` fence.
- Corrected from the official docs: the source's node selection used `else if [[ "${ROLE}" == 'Driver' ]]; then` (changed to `elif`).
- Corrected from the official docs: the stage-binaries script used `gcloud storage cp gs://my-bucket/jobs/sessionalize-logs-1.0.jar home/username`, a path relative to the working directory of the initialization action, while the later job reads `--jar=file:///home/username/sessionalize-logs-1.0.jar`. If `/home/username` does not exist on a new cluster, copying to `/home/username` would create a file with that name instead. The script here runs `mkdir -p /home/username` and copies to the full path `/home/username/sessionalize-logs-1.0.jar`.
- Don't modify configuration files (such as `core-site.xml` or `yarn-site.xml`) or restart services in initialization actions to set properties; pass cluster properties (`--properties`, or `ClusterConfig.softwareConfig.properties`) instead. In 2.0+ images worker actions run before service daemons start, so restarting services such as NodeManager or DataNode fails.
- The source also shows Console steps.
- Naming: formerly Dataproc.
- Source: https://docs.cloud.google.com/managed-spark/docs/concepts/configuring-clusters/init-actions (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source writes `gs://goog-dataproc-initialization-actions-${REGION}/...` and `--region=${REGION}` without quotes; the variables are quoted as `"${VAR}"` (in a Dockerfile `RUN` line the shell expands them the same way).

## Related

- [create-cluster.md](./create-cluster.md)
- [cluster-properties.md](./cluster-properties.md)
- [start-stop.md](./start-stop.md)
