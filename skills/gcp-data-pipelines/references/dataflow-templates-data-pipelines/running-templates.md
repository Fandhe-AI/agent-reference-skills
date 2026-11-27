---
source: https://docs.cloud.google.com/dataflow/docs/guides/templates/running-templates
---

# Run classic templates

After you create and stage a Dataflow template, run it with the Google Cloud console, the REST API (`projects.locations.templates.launch`) or `gcloud dataflow jobs run`. Template jobs can be deployed from many environments, including App Engine standard environment, Cloud Run functions and other constrained environments. To launch a Flex Template use `projects.locations.flexTemplates.launch` instead.

## Signature / Usage

### REST: custom template batch job

Reads a text file and writes an output text file. In the JSON request body, set runtime environment values in `environment`, not in `parameters`.

```text
POST https://dataflow.googleapis.com/v1b3/projects/YOUR_PROJECT_ID/locations/LOCATION/templates:launch?gcsPath=gs://YOUR_BUCKET_NAME/templates/TemplateName
```

```json
{
    "jobName": "JOB_NAME",
    "parameters": {
        "inputFile" : "gs://YOUR_BUCKET_NAME/input/my_input.txt",
        "output": "gs://YOUR_BUCKET_NAME/output/my_output"
    },
    "environment": {
        "tempLocation": "gs://YOUR_BUCKET_NAME/temp",
        "zone": "us-central1-f"
    }
}
```

### REST: custom template streaming job

Reads from a Pub/Sub subscription and writes to a BigQuery table, which must already exist with the appropriate schema.

```text
POST https://dataflow.googleapis.com/v1b3/projects/YOUR_PROJECT_ID/locations/LOCATION/templates:launch?gcsPath=GCS_PATH
```

```json
{
    "jobName": "JOB_NAME",
    "parameters": {
        "inputSubscription": "projects/YOUR_PROJECT_ID/subscriptions/YOUR_SUBSCRIPTION_NAME",
        "outputTableSpec": "YOUR_PROJECT_ID:YOUR_DATASET.YOUR_TABLE_NAME"
    },
    "environment": {
        "tempLocation": "gs://YOUR_BUCKET_NAME/temp",
        "zone": "us-central1-f"
    }
}
```

### REST: update a custom template streaming job

```text
POST https://dataflow.googleapis.com/v1b3/projects/YOUR_PROJECT_ID/locations/LOCATION/templates:launch?gcsPath=GCS_PATH
```

Adapted (not in the official docs): the subscription placeholder was `YOUR_TOPIC_NAME`; changed to `YOUR_SUBSCRIPTION_NAME` to match the preceding example and the replacement list on the same page.

```json
{
    "jobName": "JOB_NAME",
    "parameters": {
        "inputSubscription": "projects/YOUR_PROJECT_ID/subscriptions/YOUR_SUBSCRIPTION_NAME",
        "outputTableSpec": "YOUR_PROJECT_ID:YOUR_DATASET.YOUR_TABLE_NAME"
    },
    "environment": {
        "machineType": "n2-highmem-2"
    },
    "update": true
}
```

### Google API Client Library for Python

Adapted (not in the official docs): uncommented the `project`, `job`, `template` and `parameters` assignments, which the source shows only as comments although the `launch(...)` call uses them ("In this example, you must set the following variables").

```python
from googleapiclient.discovery import build

project = 'your-gcp-project'
job = 'unique-job-name'
template = 'gs://dataflow-templates/latest/Word_Count'
parameters = {
    'inputFile': 'gs://dataflow-samples/shakespeare/kinglear.txt',
    'output': 'gs://<your-gcs-bucket>/wordcount/outputs',
}

dataflow = build("dataflow", "v1b3")
request = (
    dataflow.projects()
    .templates()
    .launch(
        projectId=project,
        gcsPath=template,
        body={
            "jobName": job,
            "parameters": parameters,
        },
    )
)

response = request.execute()
```

### gcloud: custom template batch job

```bash
gcloud dataflow jobs run JOB_NAME \
    --gcs-location gs://YOUR_BUCKET_NAME/templates/MyTemplate \
    --parameters inputFile=gs://YOUR_BUCKET_NAME/input/my_input.txt,output=gs://YOUR_BUCKET_NAME/output/my_output
```

Response format:

```text
id: 2016-10-11_17_10_59-1234530157620696789
projectId: YOUR_PROJECT_ID
type: JOB_TYPE_BATCH
```

### gcloud: custom template streaming job

Reads from a Pub/Sub topic and writes to a BigQuery table, which must already exist with the appropriate schema.

```bash
gcloud dataflow jobs run JOB_NAME \
    --gcs-location gs://YOUR_BUCKET_NAME/templates/MyTemplate \
    --parameters topic=projects/project-identifier/topics/resource-name,table=my_project:my_dataset.my_table_name
```

Response format:

```text
id: 2016-10-11_17_10_59-1234530157620696789
projectId: YOUR_PROJECT_ID
type: JOB_TYPE_STREAMING
```

## Notes

- Values to set in the REST examples:
  - `YOUR_PROJECT_ID`: Your project ID
  - `LOCATION`: Dataflow region of your choice (of the job being updated for updates)
  - `JOB_NAME`: A job name of your choice (the exact name of the running job for updates)
  - `YOUR_BUCKET_NAME`: Your Cloud Storage bucket
  - `gcsPath` / `GCS_PATH`: Cloud Storage location of the template file; starts with `gs://`
  - `parameters`: Key-value pairs; template-specific
  - `tempLocation`: A location where you have write permission. Required to run Google-provided templates.
- Python client variables:
  - `project`: Your project ID
  - `job`: A unique job name of your choice
  - `template`: Cloud Storage location of the template file
  - `parameters`: Dictionary with the template parameters
- `gcloud dataflow jobs run` values:
  - `--gcs-location`: Cloud Storage location of the template file
  - `--parameters`: Comma-separated list of parameters to pass to the job. Spaces between commas and values are not allowed.
  - `--additional-experiments=block_project_ssh_keys`: Prevents VMs from accepting SSH keys stored in project metadata (the `block_project_ssh_keys` service option)
- Templated pipelines rely on files that were staged and referenced at template creation time; if you move or remove the staged files, the pipeline job fails.
- To run templates with gcloud you must have Cloud SDK version 138.0.0 or higher.
- To set the region in the Python client, include the `location` parameter; the sample uses the `projects().templates().launch` call without it.
- gcloud 593.0.0 help: `gcloud dataflow jobs run` takes `--region` (defaults to `us-central1`); the source examples omit it. In the same help, `--zone` is marked `(DEPRECATED)`: "The --zone option is deprecated; use --worker-region or --worker-zone instead."
- Adapted from the official docs: the Python client sample defined its variables only in comments (`# project = 'your-gcp-project'`, `# job = 'unique-job-name'`, `# template = ...`, `# parameters = {...}`); they are uncommented so that the names used in `launch(...)` are defined. Replace the values with your own; `<your-gcs-bucket>` is the source's placeholder inside a string.
- Corrected from the official docs: the update example used `"inputSubscription": "projects/YOUR_PROJECT_ID/subscriptions/YOUR_TOPIC_NAME"`, while its replacement list refers to `YOUR_SUBSCRIPTION_NAME`.
- Updating: the job name must exactly match the running job; verify in the Dataflow monitoring interface that a new job with the same name was created with status **Updated**. The example uses the n2-highmem-2 machine type, which has more memory and CPU per worker than the default machine type. To update a Flex Template use `projects.locations.flexTemplates.launch`.
- The source also shows Console steps for Google-provided and custom templates.
- Try these examples in a disposable project first; launched jobs incur costs.
- Source: https://docs.cloud.google.com/dataflow/docs/guides/templates/running-templates (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [dataflow-templates.md](./dataflow-templates.md)
- [run-flex-templates.md](./run-flex-templates.md)
- [provided-templates.md](./provided-templates.md)
