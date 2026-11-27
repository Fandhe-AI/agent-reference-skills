---
source: https://docs.cloud.google.com/composer/docs/composer-3/troubleshooting-dags
---

# Troubleshooting DAGs in Managed Airflow

Troubleshooting steps for common workflow issues in Managed Airflow (Gen 3): tasks that fail without logs, DAG parsing timeouts, synchronization delays, zombie tasks, SIGTERM / SIGKILL, Pod eviction, database load and connection errors, DAG runs that never end, and best practices.

## Signature / Usage

### List DAG import errors

```bash
gcloud composer environments run ENVIRONMENT_NAME \
    --location LOCATION \
    dags list-import-errors
```

### Discover zombie tasks

```text
resource.type="cloud_composer_environment"
resource.labels.environment_name="ENVIRONMENT_NAME"
log_id("airflow-scheduler")
textPayload:"Detected zombie job"
```

### Discover environment modifications (worker restarts)

Adapted (not in the official docs): the filter passes the log ID to `log_id()` without URL encoding (`cloudaudit.googleapis.com/activity` instead of `cloudaudit.googleapis.com%2Factivity`), because `log_id()` takes a non-URL-encoded log ID (see Notes).

```text
resource.type="cloud_composer_environment"
resource.labels.environment_name="ENVIRONMENT_NAME"
log_id("cloudaudit.googleapis.com/activity")
```

### Discover Airflow heartbeat timeouts

```text
resource.type="cloud_composer_environment"
resource.labels.environment_name="ENVIRONMENT_NAME"
log_id("airflow-worker")
textPayload:"Heartbeat time limit exceeded"
```

### Log entry for SIGKILL (out of memory)

```text
{local_task_job.py:102} INFO - Task exited with return code Negsignal.SIGKILL
```

`Negsignal.SIGKILL` might also appear as code `-9`.

## Options / Props

### Airflow configuration options mentioned

| Section | Key | Value / default |
|---------|-----|-----------------|
| `logging` | `logging_level` | Default `INFO`; set `DEBUG` for more verbosity, then revert to `INFO` |
| `webserver` | `dag_orientation` | `LR`, `TB`, `RL`, or `BT` (change graph view from LR to RL for large DAGs) |
| `core` | `dagbag_import_timeout` | Default 30 seconds; for example raise to 120 seconds if parsing cannot be optimized |
| `scheduler` | `scheduler_zombie_task_threshold` | New timeout in seconds; the default value is `300` |
| `celery` | `worker_concurrency` | Number of tasks a worker runs concurrently; lower it for memory problems |
| `celery_broker_transport_options` | `visibility_timeout` | Increase for tasks that run many hours (for example 3 hours is too low for 5 to 6 hour tasks) |
| `core` | `killed_task_cleanup_time` | Increase to give workers more time to finish gracefully |
| `core` | `max_active_runs_per_dag` | Number of active DAG runs per DAG; `1` for a single run at a time |

### Symptoms and fixes

| Symptom | Cause | Fix |
|---------|-------|-----|
| Task `Failed` without logs; `Dag "..." could not be found; either it does not exist or it failed to parse.`, `AirflowTaskTimeout: Timeout, PID: ...`, `Failed to import: /home/airflow/gcs/dags/example-dag.py` | DAG parsing timeouts or errors | Check worker and DAG processor logs; increase worker CPU or reduce `worker_concurrency`; avoid top-level code; `try...except` around external calls at parse time; raise `dagbag_import_timeout` |
| Task fails with no logs, `Dag ... could not be found...` after upload | DAG file synchronization delay (usually 1-2 minutes, longer with many or large files in `dags/` or `plugins/`) | Wait at least 2 minutes after uploading or updating DAGs or plugins before triggering or enabling them |
| Tasks permanently `queued`; "Log file is not found" | Airflow earlier than 2.6.3: task queued in the database but not in Celery | Upgrade to an image with Airflow 2.6.3 or later; workaround: Airflow UI Browse > Task Instances, set stuck tasks to `failed` |
| Zombie tasks | Task process terminated or unresponsive, worker overloaded, or VM shut down | See common root causes |
| `Received SIGTERM` | Zombie task, duplicate task, HPA scale down, DagFileProcessorManager lifecycle (ignorable), heartbeat race condition on a succeeded task (ignorable), resource overuse, GKE maintenance | Assign more CPU / memory to workers in Gen 3; lower `[celery]worker_concurrency` |
| `Negsignal.SIGKILL` / `-9` | Task uses more memory than the worker has | Lower `worker_concurrency`, add worker memory, use KubernetesPodOperator or GKEStartPodOperator for isolation, optimize memory |
| `Celery command failed on host: airflow-worker-...` | Resource pressure | Increase worker memory limits in Gen 3; see zombie tasks and the out of memory tutorial |
| Task fails because of Pod eviction | Worker Pod overuses node resources; worker storage is limited (1 GB to 10 GB) | Increase memory limits; make tasks idempotent and retriable; avoid downloading large files locally or reading large objects from `/data` |
| `server closed the connection unexpectedly` | Airflow database under heavy load | Avoid many `Variables.get` in top-level code (use Jinja templates), avoid `CloudLoggingHandler`, reduce `xcom_push` / `xcom_pull` in top-level Jinja, larger environment size (Medium or Large), fewer schedulers, lower parse frequency |
| `Lost connection to Postgres server during query` | `PythonOperator` or custom operator queries the Airflow DB; SQLAlchemy session not closed; connection timeout is approximately 10 minutes | Use the `airflow.utils.db.provide_session` decorator; split long functions so each has its own decorated function |
| `Can't connect to Postgres server on 'airflow-sqlproxy-service.default.svc.cluster.local' (111)` or `(104)` | Transient interruptions, maintenance, or lack of cluster resources | Idempotent tasks with retries, maintenance windows, scale or optimize the environment |
| DAG run marked successful but no task runs | `execution_date` earlier than `start_date`: timezone mismatch (for example `pendulum.parse(...)`) or dynamic `start_date` such as `airflow.utils.dates.days_ago(1)` | Same timezone for both; static `start_date` combined with `catchup=False` |
| DAG execution does not end | Tasks stuck in queued or running | Set `dagrun_timeout` and a default task execution timeout |

## Notes
- Corrected from the official docs: the source's filter for environment modifications uses `log_id("cloudaudit.googleapis.com%2Factivity")`. The Logging query language reference describes `log_id` as taking one non-URL-encoded log ID and gives `log_id("cloudaudit.googleapis.com%2Factivity")` as an example that matches nothing (https://docs.cloud.google.com/logging/docs/view/logging-query-language, as recorded in the gcp-observability skill), so the filter here uses `log_id("cloudaudit.googleapis.com/activity")`.

- Source: https://docs.cloud.google.com/composer/docs/composer-3/troubleshooting-dags (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the source writes the option as `[core]max-active-runs-per-dag` and `max-active-runs-per-dag`. The Airflow configuration reference defines it as `max_active_runs_per_dag` in the `[core]` section, with underscores, in both Airflow 2.10.5 and 3.0.0 (https://raw.githubusercontent.com/apache/airflow/2.10.5/airflow/config_templates/config.yml and https://raw.githubusercontent.com/apache/airflow/3.0.0/airflow-core/src/airflow/config_templates/config.yml, retrieved 2026-11-28). As a `gcloud composer environments update --update-airflow-configs` key it is `core-max_active_runs_per_dag` (the `SECTION-KEY` form used on the environment creation pages).
- Airflow 2 only: the troubleshooting table refers to the `execution_date` context value, `airflow.utils.dates.days_ago(1)` and `airflow.utils.db.provide_session` sessions on the Airflow database. The "Airflow 3.0.0 (2025-04-22)" section of the Apache Airflow release notes (https://raw.githubusercontent.com/apache/airflow/3.0.2/RELEASE_NOTES.rst, retrieved 2026-11-28) says "Several legacy context variables have been removed or may no longer be available in certain types of DAG runs, including:" ``conf``, ``execution_date`` and ``dag_run.external_trigger`` and "Task code can no longer directly access the metadata database. Interactions with DAG state, task history, or DAG runs must be performed via the Airflow REST API or exposed context." `days_ago` is not defined in `airflow.utils.dates` of Airflow 3.0.0 (https://raw.githubusercontent.com/apache/airflow/3.0.0/airflow-core/src/airflow/utils/dates.py, retrieved 2026-11-28). The rows are kept as the source writes them.
- Managed Airflow is the new name of Cloud Composer; this is the Managed Airflow (Gen 3) page. Gen 3 offers CeleryKubernetesExecutor (CeleryExecutor and KubernetesExecutor at once; see the troubleshooting KubernetesExecutor page). Managed Airflow Agent can analyze task logs, DAG source and metrics for failed tasks and DAG runs.
- Troubleshooting workflow: check Airflow logs (revert `logging_level` to `INFO` afterwards; leaving `DEBUG` can increase Cloud Storage costs because log files are stored in the environment's bucket), the Monitoring dashboard, Cloud Monitoring, errors on the component pages in Google Cloud console, and the Graph View for failed task instances.
- Debugging an operator failure: check task-specific errors, Airflow logs, Cloud Monitoring and operator-specific logs; fix; upload the DAG to `/dags`; clear past states in the Airflow web interface; resume or run the DAG.
- Zombie tasks (supposed to run but not running) are failed or retried per task settings; zombies can make the running task count appear to exceed worker capacity because of the delay, but capacity is not really exceeded. Undead tasks (not supposed to run) are terminated.
- Common root causes: worker out of memory (random process terminated; malformed packets possible; autoscaling can't prevent out-of-memory on particular workers); worker evicted (storage or higher-priority workloads); worker terminated during environment modifications (upgrades, package installation) or maintenance; worker under heavy load (keep CPU and memory usage below 80%); database under heavy load or temporarily unavailable (raise `scheduler_zombie_task_threshold`).
- Environment updates and upgrades interrupt currently executing tasks unless a task runs in deferrable mode; do such operations when impact is minimal and set retries. Try them in a disposable project first.
- Best practices: do not schedule programmatically generated DAGs at the same time (spread schedules, raise worker concurrency and scale up); use `dagrun_timeout` (for example 3600 seconds for one hour; when it is reached, scheduled tasks are marked failed and no task logs are available for the cancelled tasks), `execution_timeout` per task, and `max_active_runs_per_dag`; avoid excess traffic to the Airflow database (many queries, many tasks, intensive use of Airflow web interface pages).
- The source gives `dagrun_timeout=timedelta(minutes=120)` as an inline example for the DAG parameter.
- The source also shows long worker traceback and log samples, figures and Console steps (omitted).

## Related

- [monitor-environments.md](./monitor-environments.md)
- [access-control.md](./access-control.md)
