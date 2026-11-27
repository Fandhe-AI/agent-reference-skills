---
source: https://docs.cloud.google.com/composer/docs/composer-3/monitor-environments
---

# Monitor Managed Airflow environments

Managed Airflow (Gen 3) sends environment, database, worker, scheduler, DAG, Celery Executor and Airflow metrics to Cloud Monitoring, and logs from scheduler and worker containers to Cloud Logging. Metrics are enabled automatically.

## Signature / Usage

Cloud Logging filter that finds Airflow worker heartbeat timeouts in an environment (logs of Managed Airflow environments use the `cloud_composer_environment` resource type).

```text
resource.type="cloud_composer_environment"
resource.labels.environment_name="ENVIRONMENT_NAME"
log_id("airflow-worker")
textPayload:"Heartbeat time limit exceeded"
```

Metrics Explorer resources: `Cloud Composer Environment` (filter by `environment_name`, location or image version) and `Cloud Composer Workflow` (filter by `workflow_name` and `task_name`, task status or operator name). Custom dashboards: Cloud Monitoring API and `gcloud monitoring dashboards`.

## Options / Props

### Required permissions

| Access | Permission |
|--------|------------|
| Read-only logs and metrics | `logging.viewer` and `monitoring.viewer` (`roles/logging.viewer`, `roles/monitoring.viewer`) |
| Read-only logs, including private logs | `logging.privateLogViewer` (`roles/logging.privateLogViewer`) |
| Read/write metrics | `monitoring.editor` (`roles/monitoring.editor`) |

### Environment health, dependency checks and database health

| Metric | API | Description |
|--------|-----|-------------|
| Healthiness of an environment | `composer.googleapis.com/environment/healthy` | `True` if the `airflow_monitoring` liveness DAG run succeeds, `False` if it fails |
| Number of dependency checks | `composer.googleapis.com/environment/health/dependency_check_count` | Reachability checks on services required for the environment's operation |
| Number of dependency permissions checks | `composer.googleapis.com/environment/health/dependency_permissions_check_count` | Permission checks on services required for the environment's operation |
| Database health | `composer.googleapis.com/environment/database_health` | The monitoring pod pings the database every minute; `True` if a SQL connection can be established |

### Database metrics

| Database metric | API | Description |
|-----------------|-----|-------------|
| Database CPU usage | `composer.googleapis.com/environment/database/cpu/usage_time` |  |
| Database CPU cores | `composer.googleapis.com/environment/database/cpu/reserved_cores` |  |
| Database CPU utilization | `composer.googleapis.com/environment/database/cpu/utilization` |  |
| Database Memory usage | `composer.googleapis.com/environment/database/memory/bytes_used` |  |
| Database Memory quota | `composer.googleapis.com/environment/database/memory/quota` |  |
| Database Memory utilization | `composer.googleapis.com/environment/database/memory/utilization` |  |
| Database Disk usage | `composer.googleapis.com/environment/database/disk/bytes_used` |  |
| Database Disk quota | `composer.googleapis.com/environment/database/disk/quota` |  |
| Database Disk utilization | `composer.googleapis.com/environment/database/disk/utilization` |  |
| Database Connections limit | `composer.googleapis.com/environment/database/network/max_connections` |  |
| Database Connections | `composer.googleapis.com/environment/database/network/connections` |  |
| Database available for failover | `composer.googleapis.com/environment/database/available_for_failover` | Is `True` if the environment's Cloud SQL instance is in the high availability mode and is ready for failover. |
| Database automatic failover requests count | `composer.googleapis.com/environment/database/auto_failover_request_count` | Total number of auto-failover requests of the environment's Cloud SQL instance. |

### Worker, scheduler, DAG processor, triggerer and web server metrics

| Name | API | Description |
|------|-----|-------------|
| Scale Factor Target (worker) | `composer.googleapis.com/environment/worker/scale_factor_target` | Used to automatically scale the number of workers (set by the Horizontal Pod Autoscaler, used by the Airflow Worker Set Controller). Gen 3 and Gen 2 |
| Active schedulers | `composer.googleapis.com/environment/active_schedulers` | Number of active scheduler instances. |
| Active DAG processors | `composer.googleapis.com/environment/active_dag_processors` | The number of active DAG processor instances. |
| Active triggerers | `composer.googleapis.com/environment/active_triggerers` | The number of active triggerer instances. |
| Active web servers | `composer.googleapis.com/environment/active_webservers` | Number of active web server instances. |

### Quota metrics (Managed Airflow (Gen 3) only)

| Metric | API | Description |
|--------|-----|-------------|
| CPU quota limit for Managed Airflow workloads | `composer.googleapis.com/environment/workloads_cpu_quota` | Compute Engine CPU allocation quota for total virtual CPUs used by an environment; the limit applies per environment |
| CPU quota usage for Managed Airflow workloads | `composer.googleapis.com/environment/workloads_cpu_quota_usage` | Usage of the Compute Engine CPU allocation quota by an environment |

### DAG metrics

| DAG metric | API |
|------------|-----|
| Number of DAG runs | `composer.googleapis.com/workflow/run_count` |
| Duration of each DAG run | `composer.googleapis.com/workflow/run_duration` |
| Number of task runs | `composer.googleapis.com/workflow/task/run_count` |
| Duration of each task run | `composer.googleapis.com/workflow/task/run_duration` |

### Celery Executor metrics

| Celery Executor metric | API |
|------------------------|-----|
| Number of tasks in the queue | `composer.googleapis.com/environment/task_queue_length` |
| Number of online Celery workers | `composer.googleapis.com/environment/num_celery_workers` |

### Airflow metrics

| Name | API | Name in Airflow |
|------|-----|-----------------|
| Celery task non-zero exit codes | `composer.googleapis.com/environment/celery/execute_command_failure_count` | `celery.execute_command.failure` |
| Celery task publish timeouts | `composer.googleapis.com/environment/celery/task_timeout_error_count` | `celery.task_timeout_error` |
| Serialized DAG fetch duration | `composer.googleapis.com/environment/collect_db_dag_duration` | `collect_db_dags` |
| DAG refresh errors | `composer.googleapis.com/environment/dag_callback/exception_count` | `dag.callback_exceptions` |
| DAG refresh errors | `composer.googleapis.com/environment/dag_file/refresh_error_count` | `dag_file_refresh_error` |
| DAG file load time | `composer.googleapis.com/environment/dag_processing/last_duration` | `dag_processing.last_duration.<dag_file>` |
| Time since DAG file processing | `composer.googleapis.com/environment/dag_processing/last_run_elapsed_time` | `dag_processing.last_run.seconds_ago.<dag_file>` |
| DagFileProcessorManager stall count | `composer.googleapis.com/environment/dag_processing/manager_stall_count` | `dag_processing.manager_stalls` |
| DAG parsing errors | `composer.googleapis.com/environment/dag_processing/parse_error_count` | `dag_processing.import_errors` |
| Running DAG parsing processes | `composer.googleapis.com/environment/dag_processing/processes` | `dag_processing.processes` |
| Processor timeouts | `composer.googleapis.com/environment/dag_processing/processor_timeout_count` | `dag_processing.processor_timeouts` |
| Time taken to scan and import all DAG files | `composer.googleapis.com/environment/dag_processing/total_parse_time` | `dag_processing.total_parse_time` |
| Current DAG bag size | `composer.googleapis.com/environment/dagbag_size` | `dagbag_size` |
| Failed SLA miss email notifications | `composer.googleapis.com/environment/email/sla_notification_failure_count` | `sla_email_notification_failure` |
| Open slots on executor | `composer.googleapis.com/environment/executor/open_slots` | `executor.open_slots` |
| Queued tasks on executor | `composer.googleapis.com/environment/executor/queued_tasks` | `executor.queued_tasks` |
| Running tasks on executor | `composer.googleapis.com/environment/executor/running_tasks` | `executor.running_tasks` |
| Task instance successes/failures | `composer.googleapis.com/environment/finished_task_instance_count` | `ti_failures`, `ti_successes` |
| Started/finished jobs | `composer.googleapis.com/environment/job/count` | `<job_name>_start`, `<job_name>_end` |
| Job heartbeat failures | `composer.googleapis.com/environment/job/heartbeat_failure_count` | `<job_name>_heartbeat_failure` |
| Tasks created per operator | `composer.googleapis.com/environment/operator/created_task_instance_count` | `task_instance_created-<operator_name>` |
| Operator executions | `composer.googleapis.com/environment/operator/finished_task_instance_count` | `operator_failures_<operator_name>`, `operator_successes_<operator_name>` |
| Open slots in the pool | `composer.googleapis.com/environment/pool/open_slots` | `pool.open_slots.<pool_name>` |
| Queued slots in the pool | `composer.googleapis.com/environment/pool/queued_slots` | `pool.queued_slots.<pool_name>` |
| Running slots in the pool | `composer.googleapis.com/environment/pool/running_slots` | `pool.running_slots.<pool_name>` |
| Starving tasks in the pool | `composer.googleapis.com/environment/pool/starving_tasks` | `pool.starving_tasks.<pool_name>` |
| Time spent in scheduler's critical section | `composer.googleapis.com/environment/scheduler/critical_section_duration` | `scheduler.critical_section_duration` |
| Critical section lock failures | `composer.googleapis.com/environment/scheduler/critical_section_lock_failure_count` | `scheduler.critical_section_busy` |
| Externally killed tasks | `composer.googleapis.com/environment/scheduler/task/externally_killed_count` | `scheduler.tasks.killed_externally` |
| Orphaned tasks | `composer.googleapis.com/environment/scheduler/task/orphan_count` | `scheduler.orphaned_tasks.cleared`, `scheduler.orphaned_tasks.adopted` |
| Running/starving/executable tasks | `composer.googleapis.com/environment/scheduler/tasks` | `scheduler.tasks.running`, `scheduler.tasks.starving`, `scheduler.tasks.executable` |
| Scheduler heartbeats | `composer.googleapis.com/environment/scheduler_heartbeat_count` | `scheduler_heartbeat` |
| Scheduler loop duration | `composer.googleapis.com/workload/scheduler/loop_duration` | `scheduler.scheduler_loop_duration.<hostname>` |
| Failed SLA callback notifications | `composer.googleapis.com/environment/sla_callback_notification_failure_count` | `sla_callback_notification_failure` |
| Smart sensor poking exception failures | `composer.googleapis.com/environment/smart_sensor/exception_failures` | `smart_sensor_operator.exception_failures` |
| Smart sensor poking infrastructure failures | `composer.googleapis.com/environment/smart_sensor/infra_failures` | `smart_sensor_operator.infra_failures` |
| Smart sensor poking exceptions | `composer.googleapis.com/environment/smart_sensor/poked_exception` | `smart_sensor_operator.poked_exception` |
| Smart sensor successfully poked tasks | `composer.googleapis.com/environment/smart_sensor/poked_success` | `smart_sensor_operator.poked_success` |
| Smart sensor poked tasks | `composer.googleapis.com/environment/smart_sensor/poked_tasks` | `smart_sensor_operator.poked_tasks` |
| Previously succeeded task instances | `composer.googleapis.com/environment/task_instance/previously_succeeded_count` | `previously_succeeded` |
| Killed zombie tasks | `composer.googleapis.com/environment/zombie_task_killed_count` | `zombies_killed` |
| DAG run duration | `composer.googleapis.com/workflow/dag/run_duration` | `dagrun.duration.success.<dag_id>`, `dagrun.duration.failed.<dag_id>` |
| DAG dependency check duration | `composer.googleapis.com/workflow/dependency_check_duration` | `dagrun.dependency-check.<dag_id>` |
| DAG run schedule delay | `composer.googleapis.com/workflow/schedule_delay` | `dagrun.schedule_delay.<dag_id>` |
| Finished tasks | `composer.googleapis.com/workflow/task_instance/finished_count` | `ti.finish.<dag_id>.<task_id>.<state>` |
| Task instance run duration | `composer.googleapis.com/workflow/task_instance/run_duration` | `dag.<dag_id>.<task_id>.duration` |
| Started tasks | `composer.googleapis.com/workflow/task_instance/started_count` | `ti.start.<dag_id>.<task_id>` |
| Task instance queued duration | `composer.googleapis.com/workflow/task_instance/queued_duration` | `dag.<dag_id>.<task_id>.queued_duration` |
| Task CPU usage | `composer.googleapis.com/workflow/task/cpu_usage` | `task.cpu_usage.<dag_id>.<task_id>` |
| Task memory usage | `composer.googleapis.com/workflow/task/mem_usage` | `task.mem_usage.<dag_id>.<task_id>` |
| Tasks removed from DAG | `composer.googleapis.com/workflow/task/removed_from_dag_count` | `task_removed_from_dag.<dag_id>` |
| Tasks restored to DAG | `composer.googleapis.com/workflow/task/restored_to_dag_count` | `task_restored_to_dag.<dag_id>` |
| Task schedule delay | `composer.googleapis.com/workflow/task/schedule_delay` | `dagrun.schedule_delay.<dag_id>` |
| Total number of running triggers | `composer.googleapis.com/workload/triggerer/num_running_triggers` | `triggers.running` |
| Blocking triggers | `composer.googleapis.com/environment/trigger/blocking_count` | `triggers.blocked_main_thread` |
| Failed triggers | `composer.googleapis.com/environment/trigger/failed_count` | `triggers.failed` |
| Succeeded triggers | `composer.googleapis.com/environment/trigger/succeeded_count` | `triggers.succeeded` |

## Notes

- Source: https://docs.cloud.google.com/composer/docs/composer-3/monitor-environments (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Airflow 3: the SLA metric rows ("Failed SLA miss email notifications", "Failed SLA callback notifications") are kept as the source writes them. The "Airflow 3.0.0 (2025-04-22)" section of the Apache Airflow release notes (https://raw.githubusercontent.com/apache/airflow/3.0.2/RELEASE_NOTES.rst, retrieved 2026-11-28) says "**SLAs have been removed**: The legacy SLA feature, including SLA callbacks and metrics, has been removed."
- Snippet taken from https://docs.cloud.google.com/composer/docs/composer-3/troubleshooting-dags
- Managed Airflow is the new name of Cloud Composer; this is the Managed Airflow (Gen 3) page. In Gen 2 and Legacy Gen 1 the same service quotas are checked in the project where the environment is located; in Gen 3 the environment's cluster is in the tenant project.
- Monitoring metrics are enabled automatically; see Cloud Monitoring pricing for costs. Cloud Logging for Google Kubernetes Engine is disabled to avoid duplicate logging; exclusion filters can reduce log volume.
- The liveness DAG `airflow_monitoring` is stored in `dags/`, visible in the Airflow UI; its frequency and contents are immutable and must not be modified, and changes do not persist.
- Cloud Monitoring shows only metrics for completed workflow and task runs (success or failure); No Data is shown when there is no activity and for in-progress runs.
- The Airflow metrics table in the source also has a Description column, omitted here except for the entries above; Airflow metric descriptions follow the upstream Airflow metrics documentation. Other scheduler, DAG processor and triggerer metrics are provided through the Airflow metrics table.
- Use the metrics to decide on increasing environment size or doing a database cleanup. Full metric reference: https://docs.cloud.google.com/monitoring/api/metrics_gcp_c#gcp-composer
- The source also shows Console steps for Metrics Explorer and for creating alerting policies (Alerting page, filter `Cloud Composer`, resource type Cloud Composer Environment or Workflow).

## Related

- [troubleshooting-dags.md](./troubleshooting-dags.md)
- [lineage-integration.md](./lineage-integration.md)
