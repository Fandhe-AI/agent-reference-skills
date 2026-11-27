---
source: https://docs.cloud.google.com/data-fusion/docs/troubleshoot-batch-pipelines
---

# Troubleshoot batch pipelines

Causes and fixes for common Cloud Data Fusion batch pipeline failures. Managed Service for Apache Spark was formerly named Dataproc.

## Signature / Usage

### Text file busy

Error when running a batch pipeline:

```text
error=26, Text file busy
```

Fix: stop the pipeline, create a trigger on the pipeline that retries it when it fails (choose **Fails** as the event), then start the pipeline.

### SSH connection times out

```text
java.io.IOException: com.jcraft.jsch.JSchException:
java.net.ConnectException: Connection timed out (Connection timed out)
```

Fix: check for a missing firewall rule (typically port 22) and check that the Compute Engine enforcer allows the connection between your Cloud Data Fusion instance and the cluster.

### Response code 401

```text
java.io.IOException: Failed to send message for program run program_run:
Response code: 401. Error: unknown error
```

Fix: grant the Cloud Data Fusion Runner role (`roles/datafusion.runner`) to the service account used by Managed Service for Apache Spark.

### BigQuery plugin `Access Denied`

Known issue affecting BigQuery sources, sinks, Multi Table sinks and Transformation Pushdown. Example log (may differ by plugin):

```text
POST https://bigquery.googleapis.com/bigquery/v2/projects/PROJECT_ID/jobs
{
"code" : 403,
"errors" : [ {
"domain" : "global",
"message" : "Access Denied: Project xxxx: User does not have bigquery.jobs.create permission in project PROJECT_ID",
"reason" : "accessDenied"
} ],
"message" : "Access Denied: Project PROJECT_ID: User does not have bigquery.jobs.create permission in project PROJECT_ID.",
"status" : "PERMISSION_DENIED"
}
```

`PROJECT_ID` is the project ID specified in the plugin. Its service account lacks permission to do at least one of the following; grant the missing roles to that project:

- Run a BigQuery job: BigQuery Job User (`roles/bigquery.jobUser`).
- Read a BigQuery dataset: BigQuery Data Viewer (`roles/bigquery.dataViewer`).
- Create a temporary bucket: Storage Admin (`roles/storage.admin`).
- Create a BigQuery dataset or table: BigQuery Data Editor (`roles/bigquery.dataEditor`).

### Concurrent pipeline is stuck

Running many concurrent batch pipelines can strain the instance: jobs get stuck in `Starting`, `Provisioning` or `Running` states and can't be stopped through the web interface or API calls, and the web interface can become slow or unresponsive (multiple UI requests to the HTTP handler in the backend). Fix: control the number of new requests with Cloud Data Fusion flow control.

### Pipeline doesn't stop at the error threshold

A pipeline might not stop after multiple errors, even with the error threshold set to `1`. The threshold applies to exceptions raised from a directive in an otherwise unhandled failure; if the directive already uses the emitError API, the threshold is not activated. To fail at a threshold, use the `FAIL` directive: each satisfied condition counts against the error threshold.

### Ephemeral cluster deletion fails

In rare cases, deleting the ephemeral cluster after a run fails. Strongly recommended: upgrade to the most recent Cloud Data Fusion version. Otherwise configure `Max Idle Time` (available in 6.4 and later) so that Managed Service for Apache Spark deletes clusters automatically even if the explicit call on pipeline finish fails; in 6.6 and later it is 30 minutes by default, and for earlier versions the source recommends setting it manually to 30 minutes or greater. If you can't upgrade or set it, delete stale clusters manually (see Notes).

### Pipelines fail on clusters with primary or secondary workers

In Cloud Data Fusion versions 6.8 and 6.9, pipelines fail if they run on such clusters. Fix: upgrade to the patch revision `6.8.3.1`, `6.9.2.1`, or later.

```text
ERROR [provisioning-task-2:i.c.c.i.p.t.ProvisioningTask@161] - PROVISION task failed in REQUESTING_CREATE state for program run program_run:default.APP_NAME.UUID.workflow.DataPipelineWorkflow.RUN_ID due to
Caused by: io.grpc.StatusRuntimeException: CANCELLED: Failed to read message.
Caused by: com.google.protobuf.GeneratedMessageV3$Builder.parseUnknownField(Lcom/google/protobuf/CodedInputStream;Lcom/google/protobuf/ExtensionRegistryLite;I)Z.
```

### Cloud Storage plugin intermittently fails with a regular expression on Managed Service for Apache Spark 2.0

Pipelines might intermittently fail in Cloud Data Fusion version 6.10.1 when the Cloud Storage plugin uses a `*` regular expression pattern in the path and the execution environment is Managed Service for Apache Spark 2.0. Fix: update the image to version 2.1 or later, revert to an earlier version of the Cloud Storage plugin, or increase the memory allocated for the executor.

### Multiple database tables plugin fails if Reference Name contains spaces

In Cloud Data Fusion version 6.10.1 and later, the Multiple database tables batch source might fail when the **Reference Name** field contains space characters. Fix: update the plugin to version 1.4.1 or later from the Hub; the updated version doesn't allow spaces.

### NoSuchMethodError on Managed Service for Apache Spark 2.2

In Cloud Data Fusion version 6.10.1.1 and later, pipelines might fail with the following error. Fix: reconfigure the Managed Service for Apache Spark image to version 2.1, or upgrade the instance to version 6.11.

```text
java.lang.NoSuchMethodError: 'org.apache.spark.sql.catalyst.encoders.ExpressionEncoder
org.apache.spark.sql.catalyst.encoders.RowEncoder.apply(org.apache.spark.sql.types.StructType)'
```

## Notes

- Source: https://docs.cloud.google.com/data-fusion/docs/troubleshoot-batch-pipelines (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Manual cluster cleanup: determine each project where clusters were created (check the pipeline runtime arguments for a customized Managed Service for Apache Spark project ID, otherwise the `system.profile.name` provisioner settings, otherwise the instance's own project; multiple runs may use different projects), sort clusters by creation date, check for a Cloud Data Fusion version label on any cluster not in use (for example more than a day old), and delete those clusters. Confirm a cluster is unused and carries the label before deleting it, and try the procedure in a disposable project first.
- `roles/storage.admin` grants full control of objects and buckets (IAM role description); the source grants it on the plugin's project to create a temporary bucket.
- The BigQuery log block is kept as the source writes it, including the `xxxx` placeholder.
- The source also shows Console screenshots omitted here.

## Related

- [configure-clusters.md](./configure-clusters.md)
- [orchestrate-pipelines.md](./orchestrate-pipelines.md)
- [transformation-pushdown.md](./transformation-pushdown.md)
