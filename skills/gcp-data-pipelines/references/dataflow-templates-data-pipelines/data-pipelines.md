---
source: https://docs.cloud.google.com/dataflow/docs/guides/data-pipelines
---

# Dataflow Data Pipelines

Dataflow Data Pipelines automate and schedule recurring data processing workloads. They are a fully managed service for transforming and enriching data in stream and batch modes: you create batch or streaming jobs from templates and track pipeline performance metrics across consecutive executions. Data Pipelines can create recurrent job schedules, manage how Dataflow uses resources across job executions, define and monitor data freshness objectives, and show monitoring and metrics for individual stages.

## Signature / Usage

### Sample batch pipeline: BigQuery schema file

The sample uses the Cloud Storage Text to BigQuery batch template (read CSV from Cloud Storage, transform, insert into a BigQuery table with three columns). Create `bq_three_column_table.json` locally:

```json
{
  "BigQuery Schema": [
    {
      "name": "col1",
      "type": "STRING"
    },
    {
      "name": "col2",
      "type": "STRING"
    },
    {
      "name": "col3",
      "type": "INT64"
    }
  ]
}
```

### Sample batch pipeline: JavaScript transform (`split_csv_3cols.js`)

```javascript
function transform(line) {
    var values = line.split(',');
    var obj = new Object();
    obj.col1 = values[0];
    obj.col2 = values[1];
    obj.col3 = values[2];
    var jsonString = JSON.stringify(obj);
    return jsonString;
}
```

### Sample batch pipeline: upload the files

Copy the schema and the UDF to `gs://BUCKET_ID/text_to_bigquery/`:

```bash
gcloud storage cp bq_three_column_table.json gs://BUCKET_ID/text_to_bigquery/
gcloud storage cp split_csv_3cols.js gs://BUCKET_ID/text_to_bigquery/
```

Copy the CSV input (`file01.csv`) to `gs://BUCKET_ID/inputs/`:

```bash
gcloud storage cp file01.csv gs://BUCKET_ID/inputs/
```

### Sample batch pipeline: parameter values entered in the console

```text
gs://BUCKET_ID/text_to_bigquery/split_csv_3cols.js
```

```text
BUCKET_ID/text_to_bigquery/bq_three_column_table.json
```

```text
PROJECT_ID:DATASET_ID.three_column_table
```

```text
BUCKET_ID/inputs/file01.csv
```

```text
BUCKET_ID/tmp
```

## Notes

- Limits and quotas:
  - Regional availability: Data pipelines can be created in available Cloud Scheduler regions
  - Default number of pipelines per project: 500
  - Default number of pipelines per organization: 2500 (organization-level quota is disabled by default; you can opt in)
  - Quota increases: Contact Google Cloud Support; the limit is subject to Cloud Scheduler and Dataflow quotas and limits
  - User-defined labels: Can't be used to label Data Pipelines; values in the `additionalUserLabels` field are passed through to the Dataflow job
- Pipeline types:
  - Streaming data pipeline: Runs a Dataflow streaming job immediately after it's created
  - Batch data pipeline: Runs a Dataflow batch job on a user-defined schedule; the input filename can be parameterized for incremental batch processing
- Incremental batch input path placeholders:
  - `strftime()` placeholders for year, month, date, hour, minute and second (the examples use `%Y`, `%m`, `%d`, `%H`, `%M`), preceded by `%`; evaluated with the current date in the time zone of the scheduled job
  - `{[+|-][0-9]+[m|h]}`: Time shift in minutes or hours, in curly braces, appended to the path
- Examples, evaluated on April 15, 2021, 6PM PST for a batch pipeline scheduled at the start of each hour PST:
  - `gs://bucket-name/%Y-%m-%d/prefix-%H_%M.csv`: `gs://bucket-name/2021-04-15/prefix-18_00.csv`
  - `gs://bucket-name/%Y-%m-%d/prefix-%H_%M.csv{-2h}`: `gs://bucket-name/2021-04-15/prefix-16_00.csv`
- IAM roles:
  - `Datapipelines.admin` (role ID `roles/datapipelines.admin`): Can perform all data pipeline operations
  - `Datapipelines.viewer` (role ID `roles/datapipelines.viewer`): Can view data pipelines and jobs
  - `Datapipelines.invoker` (role ID `roles/datapipelines.invoker`): Can invoke a data pipeline job run (can be enabled using the API)
  - `roles/iam.serviceAccountUser` on the service account used by Cloud Scheduler: Required, whether the service account is user-specified or the default Compute Engine service account
  - `roles/iam.serviceAccountUser` for you on the Cloud Scheduler / Dataflow service account: Required to act as that account; the default Compute Engine service account is used if none is selected
- Batch job naming: every Dataflow batch job created by a batch data pipeline is named `<pipeline_id>-mp--<timestamp>-<random int>`; `timestamp` has seconds granularity, `-mp--` is reserved to mark batch data pipeline jobs, and `pipeline_id` is truncated after 27 characters.
- Parameter formatting is not verified at pipeline creation: for example `gs://bucket/Y` is evaluated as `gs://bucket/Y` because `Y` without a preceding `%` does not map to `strftime()`. If the evaluated path matches an input file, the file is picked up at the scheduled time.
- Create a data pipeline by importing a completed classic or flex template job (**+Import as a pipeline** on Job Details) or by **+Create data pipeline**. On first use of the Data Pipelines console page a setup page asks you to enable the listed APIs. Providing a Cloud Scheduler email account is optional; the default Compute Engine service account is used if it isn't specified.
- Sample batch pipeline: source and destination regions must match (your Cloud Storage bucket and BigQuery table must be in the same region); create a `tmp` folder in the bucket; choose the batch template "Text Files on Cloud Storage to BigQuery" under **Process Data in Bulk (batch)**, not the streaming one with the same name. The console parameters are JavaScript UDF path, JSON path, UDF name `transform`, BigQuery output table, Cloud Storage input path, temporary BigQuery directory and temporary location. You can edit the schedule from **Pipeline info** and run a batch pipeline on demand with **Run**.
- Sample streaming pipeline: same steps, but do not specify a schedule (the streaming job starts immediately) and pick the template under **Process Data Continuously (stream)**. If CSV files exceed several GB, choose a machine type with more memory than the default 4 vCPU type, such as an 8 vCPU high-memory type (for example `n4-highmem-8`), to avoid out-of-memory errors.
- Troubleshooting: a `503` status in Cloud Scheduler logs means Dataflow was temporarily unable to run the job; configure Cloud Scheduler retries. A `NOT_FOUND` status with log entry `type.googleapis.com/google.cloud.scheduler.logging.AttemptFinished` often means missing permissions on the Cloud Scheduler or Dataflow service accounts. The error `Pipeline Id already exist within the project` appears when a pipeline name already exists; the associated Cloud Scheduler job may still be created, so check the Cloud Scheduler console and cancel it if necessary.
- Investigating objectives: for recurring batch pipelines use the **Individual job status** and **Thread time per step** graphs; for streaming pipelines use the data freshness graph on **Pipeline info**, then the CPU and Memory Utilization graphs on **Pipeline metrics**.
- The source also shows Console click-paths. REST API documentation is the Data Pipelines reference at https://docs.cloud.google.com/dataflow/docs/reference/data-pipelines/rest. Report issues at google-data-pipelines-feedback (Google Groups).
- Source: https://docs.cloud.google.com/dataflow/docs/guides/data-pipelines (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [dataflow-templates.md](./dataflow-templates.md)
- [provided-templates.md](./provided-templates.md)
- [create-template-udf.md](./create-template-udf.md)
