---
source: https://docs.cloud.google.com/composer/docs/composer-3/launch-dataflow-pipelines
---

# Launch Dataflow pipelines from Managed Airflow

Walkthrough (Managed Airflow (Gen 3) page) that launches the Dataflow Cloud Storage Text to BigQuery batch template from an Airflow DAG. A JavaScript UDF, a JSON schema file and an input `.txt` file go into a Cloud Storage bucket; the DAG starts the Dataflow job, which loads the formatted rows into a BigQuery table.

## Signature / Usage

### Create the BigQuery dataset and table

Your BigQuery resources and the Cloud Storage bucket must be in the same Compute Engine region.

```bash
bq --location=LOCATION mk \
    --dataset PROJECT_ID:average_weather
```

```bash
bq mk --table \
PROJECT_ID:average_weather.average_weather \
location:GEOGRAPHY,average_temperature:INTEGER,month:STRING,inches_of_rain:NUMERIC,is_current:BOOLEAN,latest_measurement:DATE
```

### Create a Cloud Storage bucket

Adapted (not in the official docs): the command adds `--location=LOCATION` so that the bucket is created in the same region as the `average_weather` dataset (see Notes).

```bash
gcloud storage buckets create gs://bucketName/ --location=LOCATION
```

### Create the JSON schema file (`jsonSchema.json`)

Field names, types and modes must match the BigQuery table schema.

```json
{
    "BigQuery Schema": [
    {
        "name": "location",
        "type": "GEOGRAPHY",
        "mode": "REQUIRED"
    },
    {
        "name": "average_temperature",
        "type": "INTEGER",
        "mode": "REQUIRED"
    },
    {
        "name": "month",
        "type": "STRING",
        "mode": "REQUIRED"
    },
    {
        "name": "inches_of_rain",
        "type": "NUMERIC"
    },
    {
        "name": "is_current",
        "type": "BOOLEAN"
    },
    {
        "name": "latest_measurement",
        "type": "DATE"
    }]
}
```

### Create the UDF (`transformCSVtoJSON.js`)

The function runs once for each line of the input file.

```javascript
function transformCSVtoJSON(line) {
  var values = line.split(',');
  var properties = [
    'location',
    'average_temperature',
    'month',
    'inches_of_rain',
    'is_current',
    'latest_measurement',
  ];
  var weatherInCity = {};

  for (var count = 0; count < values.length; count++) {
    if (values[count] !== 'null') {
      weatherInCity[properties[count]] = values[count];
    }
  }

  return JSON.stringify(weatherInCity);
}
```

### Create the input file (`inputFile.txt`)

```text
POINT(40.7128 74.006),45,'July',null,true,2020-02-16
POINT(41.8781 87.6298),23,'October',13,false,2015-02-13
POINT(48.8566 2.3522),80,'December',null,true,null
POINT(6.5244 3.3792),15,'March',14,true,null
```

### Upload the files to the bucket

Upload the JSON schema, the UDF and the input file.

```bash
gcloud storage cp OBJECT_LOCATION gs://bucketName
```

### DAG (`composer-dataflow-dag.py`)

Set the Airflow variables `project_id`, `gce_zone` and `bucket_path` first (see Options / Props), then upload the DAG to the `/dags` folder of the environment's bucket. This is an Airflow 2 example: it uses `schedule_interval` and `airflow.utils.dates.days_ago`, which Airflow 3 removed (see Notes). The source's prerequisites say any Managed Airflow version works with this guide, but the DAG itself needs Airflow 2.

```python
"""Example Airflow DAG that creates a Cloud Dataflow workflow which takes a
text file and adds the rows to a BigQuery table.

This DAG relies on four Airflow variables
https://airflow.apache.org/docs/apache-airflow/stable/concepts/variables.html
* project_id - Google Cloud Project ID to use for the Cloud Dataflow cluster.
* gce_zone - Google Compute Engine zone where Cloud Dataflow cluster should be
  created.
For more info on zones where Dataflow is available see:
https://cloud.google.com/dataflow/docs/resources/locations
* bucket_path - Google Cloud Storage bucket where you've stored the User Defined
Function (.js), the input file (.txt), and the JSON schema (.json).
"""

import datetime

from airflow import models
from airflow.providers.google.cloud.operators.dataflow import (
    DataflowTemplatedJobStartOperator,
)
from airflow.utils.dates import days_ago

bucket_path = "{{var.value.bucket_path}}"
project_id = "{{var.value.project_id}}"
gce_zone = "{{var.value.gce_zone}}"


default_args = {
    # Tell airflow to start one day ago, so that it runs as soon as you upload it
    "start_date": days_ago(1),
    "dataflow_default_options": {
        "project": project_id,
        # Set to your zone
        "zone": gce_zone,
        # This is a subfolder for storing temporary files, like the staged pipeline job.
        "tempLocation": bucket_path + "/tmp/",
    },
}

# Define a DAG (directed acyclic graph) of tasks.
# Any task you create within the context manager is automatically added to the
# DAG object.
with models.DAG(
    # The id you will see in the DAG airflow page
    "composer_dataflow_dag",
    default_args=default_args,
    # The interval with which to schedule the DAG
    schedule_interval=datetime.timedelta(days=1),  # Override to match your needs
) as dag:
    start_template_job = DataflowTemplatedJobStartOperator(
        # The task id of your job
        task_id="dataflow_operator_transform_csv_to_bq",
        # The name of the template that you're using.
        # Below is a list of all the templates you can use.
        # For versions in non-production environments, use the subfolder 'latest'
        # https://cloud.google.com/dataflow/docs/guides/templates/provided-batch#gcstexttobigquery
        template="gs://dataflow-templates/latest/GCS_Text_to_BigQuery",
        # Use the link above to specify the correct parameters for your template.
        parameters={
            "javascriptTextTransformFunctionName": "transformCSVtoJSON",
            "JSONPath": bucket_path + "/jsonSchema.json",
            "javascriptTextTransformGcsPath": bucket_path + "/transformCSVtoJSON.js",
            "inputFilePattern": bucket_path + "/inputFile.txt",
            "outputTable": project_id + ":average_weather.average_weather",
            "bigQueryLoadingTemporaryDirectory": bucket_path + "/tmp/",
        },
    )
```

### View the results in BigQuery

```sql
SELECT * FROM projectId.average_weather.average_weather
```

## Options / Props

### Airflow variables

| Airflow variable | Value |
|---|---|
| `project_id` | The Project ID. Example: `example-project`. |
| `gce_zone` | Compute Engine zone where the Dataflow cluster must be created. Example: `us-central1-a`. |
| `bucket_path` | The location of the Cloud Storage bucket that you created earlier. Example: `gs://example-bucket`. |

### Placeholders

| Placeholder | Meaning |
|---|---|
| `LOCATION` | The region where the environment is located |
| `PROJECT_ID` | The Project ID |
| `bucketName` | The name of the bucket that you created |
| `OBJECT_LOCATION` | The local path to your object, for example `Desktop/transformCSVtoJSON.js` |

### BigQuery table schema (`average_weather.average_weather`)

| Column | Type | Mode |
|---|---|---|
| `location` | GEOGRAPHY | REQUIRED |
| `average_temperature` | INTEGER | REQUIRED |
| `month` | STRING | REQUIRED |
| `inches_of_rain` | NUMERIC | NULLABLE |
| `is_current` | BOOLEAN | NULLABLE |
| `latest_measurement` | DATE | NULLABLE |

## Notes

- Airflow 2 only: the DAG passes `schedule_interval`. The Apache Airflow 3.0.0 release notes say "``schedule_interval`` and ``timetable`` are removed; use ``schedule`` exclusively." (https://raw.githubusercontent.com/apache/airflow/3.0.0/RELEASE_NOTES.rst, retrieved 2026-11-28); the argument was deprecated in Airflow 2.4.0 in favor of `schedule`. Managed Airflow (Gen 3) provides environments with Airflow 2 and Airflow 3 (https://docs.cloud.google.com/composer/docs/composer-versioning-overview, retrieved 2026-11-28), so run the example in an environment with Airflow 2, or pass `schedule=` instead of `schedule_interval=` in an environment with Airflow 3. The DAG is kept verbatim. Source inconsistency: the prerequisites say "You can use any version of Managed Airflow with this guide", while the DAG uses these Airflow 2 APIs.
- Airflow 2 only: the DAG imports `days_ago` from `airflow.utils.dates`. In Airflow 2.10.5 the function warns "Function `days_ago` is deprecated and will be removed in Airflow 3.0. You can achieve equivalent behavior with `pendulum.today('UTC').add(days=-N, ...)`" (https://raw.githubusercontent.com/apache/airflow/2.10.5/airflow/utils/dates.py, retrieved 2026-11-28), and `airflow.utils.dates` in Airflow 3.0.0 no longer defines it (https://raw.githubusercontent.com/apache/airflow/3.0.0/airflow-core/src/airflow/utils/dates.py, retrieved 2026-11-28), so the import fails in an environment with Airflow 3.
- Prerequisites: an existing Managed Airflow environment (any Managed Airflow version works with this guide); the Managed Service for Apache Airflow, Dataflow, Cloud Storage and BigQuery APIs enabled; roles to manage the environment bucket and run DAGs, to create a bucket and objects, to create a BigQuery dataset and table, and to view Dataflow jobs; and an environment service account that can create Dataflow jobs, access the bucket, and read and update the BigQuery table.
- Source inconsistency: the source says that field names, types and modes in `jsonSchema.json` must match the BigQuery table schema, and its JSON schema and Python client sample set `location`, `average_temperature` and `month` to `REQUIRED`, while its `bq mk --table` command uses an inline schema. Inline schemas can't include modes and "all modes default to `NULLABLE`" (https://docs.cloud.google.com/bigquery/docs/schemas, retrieved 2026-11-19; covered by the gcp-bigquery skill), so the table created with that command has only `NULLABLE` columns. The commands are kept verbatim; to get the `REQUIRED` modes of the table schema above, create the table with a JSON schema file instead.
- Corrected from the official docs: the source's `gcloud storage buckets create gs://bucketName/` sets no location, while the page requires the bucket and the BigQuery resources to be in the same Compute Engine region and its Console steps select **Region** as the location type. The gcloud 593.0.0 help of `gcloud storage buckets create` says of `--location`: "If not specified, the location used by Cloud Storage is us. A bucket's location cannot be changed after creation." (the command's help is in the `gcp-storage` skill), so the example adds `--location=LOCATION`. Use the same region as the `bq --location=LOCATION mk` dataset.
- Make sure there are no blank lines at the end of `inputFile.txt` to avoid a Dataflow error.
- Source inconsistency: the text introduces `DataflowTemplateOperator` (and the section heading "Configure DataflowTemplateOperator"), while the DAG imports and uses `DataflowTemplatedJobStartOperator` from `airflow.providers.google.cloud.operators.dataflow`. The DAG is kept verbatim. The docstring says "four Airflow variables" but lists three.
- The source writes the `jsonSchema.json` block with a `bash` language tag; the content is unchanged and tagged `json` here. The `inputFile.txt` block has no language tag in the source and is tagged `text`; the UDF keeps the source's `javascript` tag.
- The DAG starts a Dataflow job on a daily schedule (`schedule_interval=datetime.timedelta(days=1)`); try it in a disposable project first.
- The source also shows Console steps, Python client samples to create the dataset and table, bucket-creation and upload samples in C#, Go, Java, Python and Ruby, the first JSON schema (console "Edit as text") and the Dataflow / BigQuery result-viewing steps.
- Source: https://docs.cloud.google.com/composer/docs/composer-3/launch-dataflow-pipelines (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [use-kubernetes-pod-operator.md](./use-kubernetes-pod-operator.md)
- [run-dataproc-workloads.md](./run-dataproc-workloads.md)
- [orchestrate-dags.md](./orchestrate-dags.md)
