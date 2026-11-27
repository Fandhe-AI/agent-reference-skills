---
source: https://docs.cloud.google.com/composer/docs/composer-3/schedule-and-trigger-dags
---

# Schedule and trigger Airflow DAGs

How scheduling and DAG triggering work in Airflow on a Managed Service for Apache Airflow (Gen 3) environment: schedule parameters (`schedule`, `start_date`, `catchup`, `retries`), ways to trigger a DAG, manual triggering and pausing with the Airflow CLI through gcloud.

## Signature / Usage

### Schedule an Airflow DAG

Define the schedule in the DAG file: `schedule` (a cron expression such as `0 0 * * *`, or a preset such as `@daily`), `start_date`, optionally `catchup` and `retries`, then upload the new DAG version to the environment's bucket and wait until Airflow parses it. The example runs twice a day at 00:00 and 12:00, with catchup disabled; the single task retries four more times with the default retry interval, and the logical date for retries stays the same.

```python
import datetime

from airflow.models.dag import DAG
from airflow.providers.google.cloud.operators.bigquery import BigQueryInsertJobOperator

with DAG(
  "bq_example_scheduling_dag",
  start_date=datetime.datetime(2024, 1, 1),
  schedule='0 */12 * * *',
  catchup=False
  ) as dag:

  insert_query_job = BigQueryInsertJobOperator(
    task_id="insert_query_job",
    retries=4,
    configuration={
        "query": {
            # schema: date (string), description (string)
            # example row: "20240101T120000", "DAG run: <DAG: bq_example_scheduling_dag>"
            "query": "INSERT example_dataset.example_table VALUES ('{{ ts_nodash }}', 'DAG run: {{ dag }}' )",
            "useLegacySql": False,
            "priority": "BATCH",
        }
    },
    location="us-central1"
  )

  insert_query_job
```

### Trigger a DAG manually

Run the `dags trigger` Airflow CLI command:

```bash
gcloud composer environments run ENVIRONMENT_NAME \
  --location LOCATION \
  dags trigger -- DAG_ID
```

Replace `ENVIRONMENT_NAME` with the name of the environment, `LOCATION` with the region where it is located and `DAG_ID` with the name of the DAG.

### Pause a DAG

Run the `dags pause` Airflow CLI command:

```bash
gcloud composer environments run ENVIRONMENT_NAME \
  --location LOCATION \
  dags pause -- DAG_ID
```

## Options / Props

### Scheduling concepts

| Concept | Meaning |
|---------|---------|
| Logical date | A date for which a particular DAG run is executed. Not the actual date when Airflow runs a DAG, but a period of time that a particular DAG run must process. In Airflow versions earlier than 2.2 this date is called execution date |
| Run date | A date when a particular DAG run is executed (for example 12:05 for a DAG scheduled for 12:00) |
| Schedule interval | When and how often a DAG must be executed, in terms of logical dates |
| Start date | When Airflow starts scheduling the DAG; based on the minimum start date for tasks and on the schedule interval |
| Catchup, backfill, retries | Mechanisms for executing DAG runs for past dates. Catchup executes DAG runs that did not run yet; backfill executes DAG runs for a certain range of dates; retries specify how many attempts Airflow makes when executing tasks |

### Schedule parameters

| Parameter | Description |
|-----------|-------------|
| `schedule` | Cron expression (`0 0 * * *`) or preset (`@daily`); Airflow determines logical dates from it |
| `start_date` | Airflow determines the logical date of the first DAG run from it |
| `catchup` | Optional. Whether Airflow runs all previous runs from the start date to the current date that were not executed yet. Catchup runs have their logical date in the past |
| `retries` | Optional. How many times Airflow retries failed tasks. By default, tasks in Managed Airflow are retried two times |

### First DAG run examples (as written in the source)

| `start_date` | `schedule` | First DAG run |
|--------------|------------|---------------|
| `datetime(2024, 4, 4, 16, 25)` | `30 16 * * *` | 16:30 on 5 April, 2024 |
| `datetime(2024, 4, 4, 16, 35)` | `30 16 * * *` | 16:30 on 6 April, 2024 (the start date is after the schedule interval on 4 April, 2024, so no run on 5 April) |
| `datetime(2024, 4, 4)` | `@daily` | 00:00 on April 5, 2024 |
| `datetime(2024, 4, 4, 16, 30)` | `0 * * * *` | 18:00 on April 4, 2024 (the nearest minute 0 is 17:00; the run is scheduled at the end of that schedule interval) |

### Ways to trigger a DAG

| Way | Description |
|-----|-------------|
| On a schedule | Airflow triggers the DAG based on the schedule in the DAG file |
| Manually | From Google Cloud console, Airflow UI, or an Airflow CLI command from Google Cloud CLI |
| In response to events | The standard way is to use a sensor |
| Programmatically | Airflow REST API (for example from a Python script) |
| Programmatically, in response to events | Cloud Run functions and the Airflow REST API |

## Notes

- Source: https://docs.cloud.google.com/composer/docs/composer-3/schedule-and-trigger-dags (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Airflow 3: the Apache Airflow 3.0.0 release notes say "Raw cron strings now use ``CronTriggerTimetable`` instead of ``CronDataIntervalTimetable``." (https://raw.githubusercontent.com/apache/airflow/3.0.0/RELEASE_NOTES.rst, retrieved 2026-11-28), and the "Airflow 3.0.0 (2025-04-22)" section of the later release notes (https://raw.githubusercontent.com/apache/airflow/3.0.2/RELEASE_NOTES.rst, retrieved 2026-11-28) says that DAGs "that do not explicitly set ``catchup=...`` will no longer backfill missed intervals by default"; the first-run table and the catchup text are kept as the source writes them, and the source does not say which Airflow version they describe. The later notes also say "Backfills are now fully managed by the scheduler, rather than being launched as separate command-line jobs", and the `dags` command group of the Airflow 3.0.0 CLI has no `backfill` sub-command (https://raw.githubusercontent.com/apache/airflow/3.0.0/airflow-core/src/airflow/cli/cli_config.py, retrieved 2026-11-28); the `dags backfill` Airflow CLI command in the catchup caution is an Airflow 2 command.
- Managed Service for Apache Airflow was formerly named Cloud Composer; this is the Managed Airflow (Gen 3) version of the page.
- The account needs a role that can manage objects in the environment buckets and view and trigger DAGs (see the access control page).
- The source says that to trigger a large number of DAGs you should use the Airflow REST API; triggering through Google Cloud CLI might make the environment reach quota limits for Airflow CLI commands, after which the commands are no longer executed.
- Caution (source): if you defined catchup for a DAG that runs on a schedule, Airflow schedules all non-executed DAG runs when you unpause the DAG. To backfill DAG runs for a certain date instead of catching up, run the `dags backfill` Airflow CLI command using Google Cloud CLI.
- You cannot specify a configuration for the DAG run when triggering from Google Cloud console.
- The Orchestration page in BigQuery combines scheduling information for all Airflow DAGs from all Managed Airflow (Gen 3) environments in the project, as well as other asset types available in BigQuery.
- The source's description of logical date uses the daily 12:00 example and then says "Since it runs twice per day, the period of time it must process is the past 12 hours"; the text is not reconciled here.
- The source also shows Console and Airflow UI steps for triggering and pausing.

## Related

- [write-dags.md](./write-dags.md)
- [manage-dags.md](./manage-dags.md)
- [test-dags.md](./test-dags.md)
