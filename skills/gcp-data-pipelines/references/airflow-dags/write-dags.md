---
source: https://docs.cloud.google.com/composer/docs/composer-3/write-dags
---

# Write Airflow DAGs

How to write an Apache Airflow DAG that runs in a Managed Service for Apache Airflow environment (Managed Airflow (Gen 3) version of the page): DAG definition, operators and tasks, task relationships, popular operators (Bash, Python, Google Cloud, Email), failure notifications, workflow guidelines, FAQs and the table of deprecated and removed Airflow operators. Because Apache Airflow does not provide strong DAG and task isolation, the source recommends separate production and test environments.

## Signature / Usage

### Full DAG workflow example in Python

A complete working DAG template with two tasks, `hello_python` and `goodbye_bash`. This is an Airflow 2 example: it uses `schedule_interval`, which Airflow 3 removed (see Notes).

```python
import datetime

from airflow import models

from airflow.operators.bash import BashOperator
from airflow.operators.python import PythonOperator



default_dag_args = {
    # The start_date describes when a DAG is valid / can be run. Set this to a
    # fixed point in time rather than dynamically, since it is evaluated every
    # time a DAG is parsed. See:
    # https://airflow.apache.org/faq.html#what-s-the-deal-with-start-date
    "start_date": datetime.datetime(2018, 1, 1),
}

# Define a DAG (directed acyclic graph) of tasks.
# Any task you create within the context manager is automatically added to the
# DAG object.
with models.DAG(
    "composer_sample_simple_greeting",
    schedule_interval=datetime.timedelta(days=1),
    default_args=default_dag_args,
) as dag:
    def greeting():
        import logging

        logging.info("Hello World!")

    # An instance of an operator is called a task. In this case, the
    # hello_python task calls the "greeting" Python function.
    hello_python = PythonOperator(task_id="hello", python_callable=greeting)

    # Likewise, the goodbye_bash task calls a Bash script.
    goodbye_bash = BashOperator(task_id="bye", bash_command="echo Goodbye.")

    # Define the order in which the tasks complete by using the >> and <<
    # operators. In this example, hello_python executes before goodbye_bash.
    hello_python >> goodbye_bash
```

### Google Cloud operators (BigQuery fragment)

Fragment from the source; the variables it uses (`RECENT_QUESTIONS_QUERY`, `project_id`, `bq_dataset_name`, `bq_recent_questions_table_id`, `location`) are defined elsewhere in the source sample.

```text
from airflow.providers.google.cloud.operators import bigquery
from airflow.providers.google.cloud.transfers import bigquery_to_gcs

    bq_recent_questions_query = bigquery.BigQueryInsertJobOperator(
        task_id="bq_recent_questions_query",
        configuration={
            "query": {
                "query": RECENT_QUESTIONS_QUERY,
                "useLegacySql": False,
                "destinationTable": {
                    "projectId": project_id,
                    "datasetId": bq_dataset_name,
                    "tableId": bq_recent_questions_table_id,
                },
            }
        },
        location=location,
    )
```

### Notifications on operator failure

Set `email_on_failure` to `True` to send an email notification when an operator in the DAG fails. To send email notifications from a Managed Airflow environment, configure the environment to use SendGrid. Fragment (`yesterday` and `project_id` are defined elsewhere in the source sample). It also uses `schedule_interval` (Airflow 2 only, see Notes):

```text
from airflow import models

default_dag_args = {
    "start_date": yesterday,
    # Email whenever an Operator in the DAG fails.
    "email": "{{var.value.email}}",
    "email_on_failure": True,
    "email_on_retry": False,
    "retries": 1,
    "retry_delay": datetime.timedelta(minutes=5),
    "project_id": project_id,
}

with models.DAG(
    "composer_sample_bq_notify",
    schedule_interval=datetime.timedelta(weeks=4),
    default_args=default_dag_args,
) as dag:
```

## Options / Props

### Operators shown in the source

| Operator | Use | Notes from the source |
|----------|-----|-----------------------|
| `BashOperator` | Run command-line programs | Runs the commands in a Bash script on an Airflow worker (a Debian-based Docker container). Includes the `gcloud` command (with `gcloud storage`), the `bq` command and the `kubectl` command. To access pods in the GKE cluster, use namespace-aware `kubectl` commands (`--all-namespaces`, or `-n <namespace>`) |
| `PythonOperator` | Run arbitrary Python code | Runs in a container that includes packages for the Managed Airflow image version used in the environment |
| Google Cloud operators (for example BigQuery operators) | Run tasks that use Google Cloud products | Managed Airflow automatically configures Airflow connections for many Google Cloud services |
| `EmailOperator` | Send email from a DAG | Requires the environment to be configured to use SendGrid |
| `TriggerDagRunOperator` | Trigger DAG B after DAG A | Put it at the end of DAG A |
| `KubernetesPodOperator` / `GKEStartPodOperator` | CPU- and memory-heavy tasks (instead of running them in the node pool where the schedulers, workers and web servers run), GPU tasks (`GKEStartPodOperator` with a separate GKE cluster that has GPU machines) | The page also says "we don't recommend launching pods into an environment's cluster"; see the Source inconsistency line in Notes for how this differs from the KubernetesPodOperator page |
| `DockerOperator` | Not recommended | Only to launch containers on a remote Docker installation; in a Managed Airflow environment the operator has no access to Docker daemons |
| `SubDagOperator` | Not recommended | Use grouping of tasks inside DAGs instead |

### Deprecated and removed Airflow operators

If an operator is listed as removed, it already became unavailable in one of the released Airflow builds in Managed Airflow (Gen 3). If an operator is listed as deprecated, it will be removed in a future Airflow build. Avoid these operators and update DAGs to the replacement operators.

| Deprecated operator | Status and versions | Replacement operator | Replacement availability and versions |
|---------------------|---------------------|----------------------|---------------------------------------|
| `AutoMLBatchPredictOperator` | Removed in 13.0.0. Versions: `composer-3-airflow-2.10.5-build.0, composer-3-airflow-2.10.2-build.12, composer-3-airflow-2.9.3-build.19, composer-2.12.1-airflow-2.10.5, composer-2.12.0-airflow-2.10.2, composer-2.12.0-airflow-2.9.3` | `vertex_ai.batch_prediction_job` | Available in 10.24.0. Versions: `composer-3-airflow-2.9.3-build.4, composer-2.9.8-airflow-2.9.3` |
| `AutoMLCreateDatasetOperator` | Removed in 19.0.0. Versions: `composer-3-airflow-2.10.5-build.22, composer-2.16.0-airflow-2.10.5` | `vertex_ai.dataset.CreateDatasetOperator`, `translate.TranslateCreateDatasetOperator` | Available in 19.0.0. Versions: `composer-3-airflow-2.10.5-build.22, composer-2.16.0-airflow-2.10.5` |
| `AutoMLDatasetLink` | Removed in 16.0.0. Versions: `composer-3-airflow-2.10.5-build.12, composer-2.14.0-airflow-2.10.5` | `TranslationLegacyDatasetLink` | Available in 10.19.0. Versions: `composer-3-airflow-2.9.1-build.0, composer-3-airflow-2.7.3-build.9, composer-2.8.6-airflow-2.9.1, composer-2.8.6-airflow-2.7.3` |
| `AutoMLDatasetListLink` | Removed in 16.0.0. Versions: `composer-3-airflow-2.10.5-build.12, composer-2.14.0-airflow-2.10.5` | `TranslationDatasetListLink` | Available in 10.19.0. Versions: `composer-3-airflow-2.9.1-build.0, composer-3-airflow-2.7.3-build.9, composer-2.8.6-airflow-2.9.1, composer-2.8.6-airflow-2.7.3` |
| `AutoMLDeleteDatasetOperator` | Removed in 19.0.0. Versions: `composer-3-airflow-2.10.5-build.22, composer-2.16.0-airflow-2.10.5` | `vertex_ai.dataset.ListDatasetsOperator`, `translate.TranslateDatasetsListOperator` | Available in 19.0.0. Versions: `composer-3-airflow-2.10.5-build.22, composer-2.16.0-airflow-2.10.5` |
| `AutoMLDeleteModelOperator` | Removed in 19.0.0. Versions: `composer-3-airflow-2.10.5-build.22, composer-2.16.0-airflow-2.10.5` | `vertex_ai.model_service.DeleteModelOperator`, `translate.TranslateDeleteModelOperator` | Available in 19.0.0. Versions: `composer-3-airflow-2.10.5-build.22, composer-2.16.0-airflow-2.10.5` |
| `AutoMLDeployModelOperator` | Removed in 19.0.0. Versions: `composer-3-airflow-2.10.5-build.22, composer-2.16.0-airflow-2.10.5` | `vertex_ai.endpoint_service.DeployModelOperator` | Available in 19.0.0. Versions: `composer-3-airflow-2.10.5-build.22, composer-2.16.0-airflow-2.10.5` |
| `AutoMLGetModelOperator` | Removed in 19.0.0. Versions: `composer-3-airflow-2.10.5-build.22, composer-2.16.0-airflow-2.10.5` | `vertex_ai.model_service.GetModelOperator` | Available in 19.0.0. Versions: `composer-3-airflow-2.10.5-build.22, composer-2.16.0-airflow-2.10.5` |
| `AutoMLImportDataOperator` | Removed in 19.0.0. Versions: `composer-3-airflow-2.10.5-build.22, composer-2.16.0-airflow-2.10.5` | `vertex_ai.dataset.ImportDataOperator`, `translate.TranslateImportDataOperator` | Available in 19.0.0. Versions: `composer-3-airflow-2.10.5-build.22, composer-2.16.0-airflow-2.10.5` |
| `AutoMLListDatasetOperator` | Removed in 19.0.0. Versions: `composer-3-airflow-2.10.5-build.22, composer-2.16.0-airflow-2.10.5` | `vertex_ai.dataset.ListDatasetsOperator`, `translate.TranslateDatasetsListOperator` | Available in 19.0.0. Versions: `composer-3-airflow-2.10.5-build.22, composer-2.16.0-airflow-2.10.5` |
| `AutoMLModelLink` | Removed in 16.0.0. Versions: `composer-3-airflow-2.10.5-build.12, composer-2.14.0-airflow-2.10.5` | `TranslationLegacyModelLink` | Available in 10.19.0. Versions: `composer-3-airflow-2.9.1-build.0, composer-3-airflow-2.7.3-build.9, composer-2.8.6-airflow-2.9.1, composer-2.8.6-airflow-2.7.3` |
| `AutoMLModelPredictLink` | Removed in 16.0.0. Versions: `composer-3-airflow-2.10.5-build.12, composer-2.14.0-airflow-2.10.5` | `TranslationLegacyModelPredictLink` | Available in 10.19.0. Versions: `composer-3-airflow-2.9.1-build.0, composer-3-airflow-2.7.3-build.9, composer-2.8.6-airflow-2.9.1, composer-2.8.6-airflow-2.7.3` |
| `AutoMLModelTrainLink` | Removed in 16.0.0. Versions: `composer-3-airflow-2.10.5-build.12, composer-2.14.0-airflow-2.10.5` | `TranslationLegacyModelTrainLink` | Available in 10.19.0. Versions: `composer-3-airflow-2.9.1-build.0, composer-3-airflow-2.7.3-build.9, composer-2.8.6-airflow-2.9.1, composer-2.8.6-airflow-2.7.3` |
| `AutoMLPredictOperator` | Removed in 19.0.0. Versions: `composer-3-airflow-2.10.5-build.22, composer-2.16.0-airflow-2.10.5` | `TextGenerationModelPredictOperator`, `TranslateTextOperator` | Available in 19.0.0. Versions: `composer-3-airflow-2.10.5-build.22, composer-2.16.0-airflow-2.10.5` |
| `AutoMLTablesListColumnSpecsOperator` | Removed in 19.0.0. Versions: `composer-3-airflow-2.10.5-build.22, composer-2.16.0-airflow-2.10.5` | No replacement (legacy version of AutoML Tables shut down) | — |
| `AutoMLTablesListTableSpecsOperator` | Removed in 19.0.0. Versions: `composer-3-airflow-2.10.5-build.22, composer-2.16.0-airflow-2.10.5` | No replacement (legacy version of AutoML Tables shut down) | — |
| `AutoMLTablesUpdateDatasetOperator` | Removed in 19.0.0. Versions: `composer-3-airflow-2.10.5-build.22, composer-2.16.0-airflow-2.10.5` | `vertex_ai.dataset.UpdateDatasetOperator` | Available in 19.0.0. Versions: `composer-3-airflow-2.10.5-build.22, composer-2.16.0-airflow-2.10.5` |
| `AutoMLTrainModelOperator` | Removed in 19.0.0. Versions: `composer-3-airflow-2.10.5-build.22, composer-2.16.0-airflow-2.10.5` | `vertex_ai.auto_ml.CreateAutoMLTabularTrainingJobOperator`, `CreateAutoMLVideoTrainingJobOperator`, `CreateAutoMLImageTrainingJobOperator`, `SupervisedFineTuningTrainOperator`, `TranslateCreateModelOperator` | Available in 19.0.0. Versions: `composer-3-airflow-2.10.5-build.22, composer-2.16.0-airflow-2.10.5` |
| `BigQueryCreateEmptyTableOperator` | Removed in 17.0.0. Versions: `composer-3-airflow-2.10.5-build.12, composer-2.14.0-airflow-2.10.5` | `BigQueryCreateTableOperator` | Available in 17.0.0. Versions: `composer-3-airflow-2.10.5-build.12, composer-2.14.0-airflow-2.10.5` |
| `BigQueryCreateExternalTableOperator` | Removed in 17.0.0. Versions: `composer-3-airflow-2.10.5-build.12, composer-2.14.0-airflow-2.10.5` | `BigQueryCreateTableOperator` | Available in 17.0.0. Versions: `composer-3-airflow-2.10.5-build.12, composer-2.14.0-airflow-2.10.5` |
| `BigQueryExecuteQueryOperator` | Removed in 11.0.0. Versions: `composer-3-airflow-2.10.5-build.0, composer-3-airflow-2.10.2-build.12, composer-3-airflow-2.9.3-build.19, composer-2.12.1-airflow-2.10.5, composer-2.12.0-airflow-2.10.2, composer-2.12.0-airflow-2.9.3` | `BigQueryInsertJobOperator` | Available in 1.0.0. Versions: `composer-3-*, composer-2-*` |
| `BigQueryPatchDatasetOperator` | Removed in 11.0.0. Versions: `composer-3-airflow-2.10.5-build.0, composer-3-airflow-2.10.2-build.12, composer-3-airflow-2.9.3-build.19, composer-2.12.1-airflow-2.10.5, composer-2.12.0-airflow-2.10.2, composer-2.12.0-airflow-2.9.3` | `BigQueryUpdateDatasetOperator` | Available in 1.0.0. Versions: `composer-3-*, composer-2-*` |
| `BigQueryTableExistenceAsyncSensor` | Removed in 11.0.0. Versions: `composer-3-airflow-2.10.5-build.0, composer-3-airflow-2.10.2-build.12, composer-3-airflow-2.9.3-build.19, composer-2.12.1-airflow-2.10.5, composer-2.12.0-airflow-2.10.2, composer-2.12.0-airflow-2.9.3` | `BigQueryTableExistenceSensor` | Available in 8.12.0. Versions: `composer-3-*, composer-2.3.0-airflow-2.5.1, composer-2.3.0-airflow-2.4.3` |
| `BigQueryTableExistencePartitionAsyncSensor` | Removed in 11.0.0. Versions: `composer-3-airflow-2.10.5-build.0, composer-3-airflow-2.10.2-build.12, composer-3-airflow-2.9.3-build.19, composer-2.12.1-airflow-2.10.5, composer-2.12.0-airflow-2.10.2, composer-2.12.0-airflow-2.9.3` | `BigQueryTablePartitionExistenceSensor` | Available in 8.12.0. Versions: `composer-3-*, composer-2.3.0-airflow-2.5.1, composer-2.3.0-airflow-2.4.3` |
| `CloudAutoMLHook` | Removed in 19.0.0. Versions: `composer-3-airflow-2.10.5-build.22, composer-2.16.0-airflow-2.10.5` | `vertex_ai.auto_ml.AutoMLHook`, `translate.TranslateHook` | Available in 19.0.0. Versions: `composer-3-airflow-2.10.5-build.22, composer-2.16.0-airflow-2.10.5` |
| `CloudComposerEnvironmentSensor` | Removed in 11.0.0. Versions: `composer-3-airflow-2.10.5-build.0, composer-3-airflow-2.10.2-build.12, composer-3-airflow-2.9.3-build.19, composer-2.12.1-airflow-2.10.5, composer-2.12.0-airflow-2.10.2, composer-2.12.0-airflow-2.9.3` | `CloudComposerCreateEnvironmentOperator`, `CloudComposerDeleteEnvironmentOperator`, `CloudComposerUpdateEnvironmentOperator` | Available in 8.13.0. Versions: `composer-3-*, composer-2.3.0-airflow-2.5.1, composer-2.3.0-airflow-2.4.3` |
| `CloudDataCatalogCreateEntryGroupOperator` | Deprecated in 16.1.0. Versions: `composer-3-airflow-2.10.5-build.12, composer-2.14.0-airflow-2.10.5` | `DataplexCatalogCreateEntryGroupOperator` | Available in 21.0.0. Versions: `composer-3-airflow-3.1.7-build.11, composer-3-airflow-2.11.1-build.7, composer-2.17.4-airflow-2.11.1` |
| `CloudDataCatalogCreateEntryOperator` | Deprecated in 16.1.0. Versions: `composer-3-airflow-2.10.5-build.12, composer-2.14.0-airflow-2.10.5` | `DataplexCatalogCreateEntryOperator` | Available in 21.0.0. Versions: `composer-3-airflow-3.1.7-build.11, composer-3-airflow-2.11.1-build.7, composer-2.17.4-airflow-2.11.1` |
| `CloudDataCatalogCreateTagOperator` | Deprecated in 16.1.0. Versions: `composer-3-airflow-2.10.5-build.12, composer-2.14.0-airflow-2.10.5` | `DataplexCatalogCreateEntryOperator`, `DataplexCatalogUpdateEntryOperator` | Available in 21.0.0. Versions: `composer-3-airflow-3.1.7-build.11, composer-3-airflow-2.11.1-build.7, composer-2.17.4-airflow-2.11.1` |
| `CloudDataCatalogCreateTagTemplateFieldOperator` | Deprecated in 16.1.0. Versions: `composer-3-airflow-2.10.5-build.12, composer-2.14.0-airflow-2.10.5` | `DataplexCatalogUpdateAspectTypeOperator`, `DataplexCatalogCreateAspectTypeOperator` | Available in 21.0.0. Versions: `composer-3-airflow-3.1.7-build.11, composer-3-airflow-2.11.1-build.7, composer-2.17.4-airflow-2.11.1` |
| `CloudDataCatalogCreateTagTemplateOperator` | Deprecated in 16.1.0. Versions: `composer-3-airflow-2.10.5-build.12, composer-2.14.0-airflow-2.10.5` | `DataplexCatalogCreateAspectTypeOperator` | Available in 21.0.0. Versions: `composer-3-airflow-3.1.7-build.11, composer-3-airflow-2.11.1-build.7, composer-2.17.4-airflow-2.11.1` |
| `CloudDataCatalogDeleteEntryGroupOperator` | Deprecated in 16.1.0. Versions: `composer-3-airflow-2.10.5-build.12, composer-2.14.0-airflow-2.10.5` | `DataplexCatalogDeleteEntryGroupOperator` | Available in 21.0.0. Versions: `composer-3-airflow-3.1.7-build.11, composer-3-airflow-2.11.1-build.7, composer-2.17.4-airflow-2.11.1` |
| `CloudDataCatalogDeleteTagOperator` | Deprecated in 16.1.0. Versions: `composer-3-airflow-2.10.5-build.12, composer-2.14.0-airflow-2.10.5` | `DataplexCatalogUpdateEntryOperator` | Available in 21.0.0. Versions: `composer-3-airflow-3.1.7-build.11, composer-3-airflow-2.11.1-build.7, composer-2.17.4-airflow-2.11.1` |
| `CloudDataCatalogDeleteTagTemplateFieldOperator` | Deprecated in 16.1.0. Versions: `composer-3-airflow-2.10.5-build.12, composer-2.14.0-airflow-2.10.5` | `DataplexCatalogUpdateAspectTypeOperator` | Available in 21.0.0. Versions: `composer-3-airflow-3.1.7-build.11, composer-3-airflow-2.11.1-build.7, composer-2.17.4-airflow-2.11.1` |
| `CloudDataCatalogDeleteTagTemplateOperator` | Deprecated in 16.1.0. Versions: `composer-3-airflow-2.10.5-build.12, composer-2.14.0-airflow-2.10.5` | `DataplexCatalogDeleteAspectTypeOperator` | Available in 21.0.0. Versions: `composer-3-airflow-3.1.7-build.11, composer-3-airflow-2.11.1-build.7, composer-2.17.4-airflow-2.11.1` |
| `CloudDataCatalogGetEntryGroupOperator` | Deprecated in 16.1.0. Versions: `composer-3-airflow-2.10.5-build.12, composer-2.14.0-airflow-2.10.5` | `DataplexCatalogGetEntryGroupOperator` | Available in 21.0.0. Versions: `composer-3-airflow-3.1.7-build.11, composer-3-airflow-2.11.1-build.7, composer-2.17.4-airflow-2.11.1` |
| `CloudDataCatalogGetEntryOperator` | Deprecated in 16.1.0. Versions: `composer-3-airflow-2.10.5-build.12, composer-2.14.0-airflow-2.10.5` | `DataplexCatalogGetEntryOperator` | Available in 21.0.0. Versions: `composer-3-airflow-3.1.7-build.11, composer-3-airflow-2.11.1-build.7, composer-2.17.4-airflow-2.11.1` |
| `CloudDataCatalogGetTagTemplateOperator` | Deprecated in 16.1.0. Versions: `composer-3-airflow-2.10.5-build.12, composer-2.14.0-airflow-2.10.5` | `DataplexCatalogGetAspectTypeOperator` | Available in 21.0.0. Versions: `composer-3-airflow-3.1.7-build.11, composer-3-airflow-2.11.1-build.7, composer-2.17.4-airflow-2.11.1` |
| `CloudDataCatalogHook` | Deprecated in 16.1.0. Versions: `composer-3-airflow-2.10.5-build.12, composer-2.14.0-airflow-2.10.5` | `DataplexHook` | Available in 21.0.0. Versions: `composer-3-airflow-3.1.7-build.11, composer-3-airflow-2.11.1-build.7, composer-2.17.4-airflow-2.11.1` |
| `CloudDataCatalogListTagsOperator` | Deprecated in 16.1.0. Versions: `composer-3-airflow-2.10.5-build.12, composer-2.14.0-airflow-2.10.5` | `DataplexCatalogGetEntryOperator` | Available in 21.0.0. Versions: `composer-3-airflow-3.1.7-build.11, composer-3-airflow-2.11.1-build.7, composer-2.17.4-airflow-2.11.1` |
| `CloudDataCatalogLookupEntryOperator` | Deprecated in 16.1.0. Versions: `composer-3-airflow-2.10.5-build.12, composer-2.14.0-airflow-2.10.5` | `DataplexCatalogLookupEntryOperator` | Available in 21.0.0. Versions: `composer-3-airflow-3.1.7-build.11, composer-3-airflow-2.11.1-build.7, composer-2.17.4-airflow-2.11.1` |
| `CloudDataCatalogRenameTagTemplateFieldOperator` | Deprecated in 16.1.0. Versions: `composer-3-airflow-2.10.5-build.12, composer-2.14.0-airflow-2.10.5` | `DataplexCatalogUpdateAspectTypeOperator` | Available in 21.0.0. Versions: `composer-3-airflow-3.1.7-build.11, composer-3-airflow-2.11.1-build.7, composer-2.17.4-airflow-2.11.1` |
| `CloudDataCatalogSearchCatalogOperator` | Deprecated in 16.1.0. Versions: `composer-3-airflow-2.10.5-build.12, composer-2.14.0-airflow-2.10.5` | `DataplexCatalogSearchEntriesOperator` | Available in 21.0.0. Versions: `composer-3-airflow-3.1.7-build.11, composer-3-airflow-2.11.1-build.7, composer-2.17.4-airflow-2.11.1` |
| `CloudDataCatalogUpdateEntryOperator` | Deprecated in 16.1.0. Versions: `composer-3-airflow-2.10.5-build.12, composer-2.14.0-airflow-2.10.5` | `DataplexCatalogUpdateEntryOperator` | Available in 21.0.0. Versions: `composer-3-airflow-3.1.7-build.11, composer-3-airflow-2.11.1-build.7, composer-2.17.4-airflow-2.11.1` |
| `CloudDataCatalogUpdateTagOperator` | Deprecated in 16.1.0. Versions: `composer-3-airflow-2.10.5-build.12, composer-2.14.0-airflow-2.10.5` | `DataplexCatalogUpdateEntryOperator` | Available in 21.0.0. Versions: `composer-3-airflow-3.1.7-build.11, composer-3-airflow-2.11.1-build.7, composer-2.17.4-airflow-2.11.1` |
| `CloudDataCatalogUpdateTagTemplateFieldOperator` | Deprecated in 16.1.0. Versions: `composer-3-airflow-2.10.5-build.12, composer-2.14.0-airflow-2.10.5` | `DataplexCatalogUpdateAspectTypeOperator` | Available in 21.0.0. Versions: `composer-3-airflow-3.1.7-build.11, composer-3-airflow-2.11.1-build.7, composer-2.17.4-airflow-2.11.1` |
| `CloudDataCatalogUpdateTagTemplateOperator` | Deprecated in 16.1.0. Versions: `composer-3-airflow-2.10.5-build.12, composer-2.14.0-airflow-2.10.5` | `DataplexCatalogUpdateAspectTypeOperator` | Available in 21.0.0. Versions: `composer-3-airflow-3.1.7-build.11, composer-3-airflow-2.11.1-build.7, composer-2.17.4-airflow-2.11.1` |
| `CountTokensOperator` | Deprecated in 18.1.0. Versions: `composer-3-airflow-2.10.5-build.22, composer-2.16.0-airflow-2.10.5` | `GenAICountTokensOperator` | Available in 21.0.0. Versions: `composer-3-airflow-3.1.7-build.11, composer-3-airflow-2.11.1-build.7, composer-2.17.4-airflow-2.11.1` |
| `CreateAutoMLTextTrainingJobOperator` | Removed in 11.0.0. Versions: `composer-3-airflow-2.10.5-build.0, composer-3-airflow-2.10.2-build.12, composer-3-airflow-2.9.3-build.19, composer-2.12.1-airflow-2.10.5, composer-2.12.0-airflow-2.10.2, composer-2.12.0-airflow-2.9.3` | `SupervisedFineTuningTrainOperator` | Available in 10.23.0. Versions: `composer-3-airflow-2.9.3-build.1, composer-3-airflow-2.9.1-build.8, composer-2.9.5-airflow-2.9.3, composer-2.9.5-airflow-2.9.1` |
| `CreateCachedContentOperator` | Deprecated in 18.1.0. Versions: `composer-3-airflow-2.10.5-build.22, composer-2.16.0-airflow-2.10.5` | `GenAICreateCachedContentOperator` | Available in 21.0.0. Versions: `composer-3-airflow-3.1.7-build.11, composer-3-airflow-2.11.1-build.7, composer-2.17.4-airflow-2.11.1` |
| `CreateDataPipelineOperator` | Removed in 12.0.0. Versions: `composer-3-airflow-2.10.5-build.0, composer-3-airflow-2.10.2-build.12, composer-3-airflow-2.9.3-build.19, composer-2.12.1-airflow-2.10.5, composer-2.12.0-airflow-2.10.2, composer-2.12.0-airflow-2.9.3` | `DataflowCreatePipelineOperator` | Available in 10.20.0. Versions: `composer-3-airflow-2.9.1-build.0, composer-3-airflow-2.7.3-build.9, composer-2.8.6-airflow-2.9.1, composer-2.8.6-airflow-2.7.3` |
| `DataCatalogEntryGroupLink` | Deprecated in 16.1.0. Versions: `composer-3-airflow-2.10.5-build.12, composer-2.14.0-airflow-2.10.5` | `DataplexCatalogEntryGroupLink` | Available in 21.0.0. Versions: `composer-3-airflow-3.1.7-build.11, composer-3-airflow-2.11.1-build.7, composer-2.17.4-airflow-2.11.1` |
| `DataCatalogEntryLink` | Deprecated in 16.1.0. Versions: `composer-3-airflow-2.10.5-build.12, composer-2.14.0-airflow-2.10.5` | `DataplexCatalogEntryLink` | Available in 21.0.0. Versions: `composer-3-airflow-3.1.7-build.11, composer-3-airflow-2.11.1-build.7, composer-2.17.4-airflow-2.11.1` |
| `DataCatalogTagTemplateLink` | Deprecated in 16.1.0. Versions: `composer-3-airflow-2.10.5-build.12, composer-2.14.0-airflow-2.10.5` | `DataplexCatalogAspectTypeLink` | Available in 21.0.0. Versions: `composer-3-airflow-3.1.7-build.11, composer-3-airflow-2.11.1-build.7, composer-2.17.4-airflow-2.11.1` |
| `DataflowCreateJavaJobOperator` | Removed in 11.0.0. Versions: `composer-3-airflow-2.10.5-build.0, composer-3-airflow-2.10.2-build.12, composer-3-airflow-2.9.3-build.19, composer-2.12.1-airflow-2.10.5, composer-2.12.0-airflow-2.10.2, composer-2.12.0-airflow-2.9.3` | `beam.BeamRunJavaPipelineOperator` | Available in `apache-airflow-providers-apache-beam==1.0.0`. Versions: `composer-3-*, composer-2-*` |
| `DataflowCreatePythonJobOperator` | Removed in 11.0.0. Versions: `composer-3-airflow-2.10.5-build.0, composer-3-airflow-2.10.2-build.12, composer-3-airflow-2.9.3-build.19, composer-2.12.1-airflow-2.10.5, composer-2.12.0-airflow-2.10.2, composer-2.12.0-airflow-2.9.3` | `beam.BeamRunPythonPipelineOperator` | Available in `apache-airflow-providers-apache-beam==1.0.0`. Versions: `composer-3-*, composer-2-*` |
| `DataflowStartSqlJobOperator` | Removed in 13.0.0. Versions: `composer-3-airflow-2.10.5-build.0, composer-3-airflow-2.10.2-build.12, composer-3-airflow-2.9.3-build.19, composer-2.12.1-airflow-2.10.5, composer-2.12.0-airflow-2.10.2, composer-2.12.0-airflow-2.9.3` | `DataflowStartYamlJobOperator` | Available in 10.23.0. Versions: `composer-3-airflow-2.9.3-build.1, composer-3-airflow-2.9.1-build.8, composer-2.9.5-airflow-2.9.3, composer-2.9.5-airflow-2.9.1` |
| `DataPipelineHook` | Removed in 12.0.0. Versions: `composer-3-airflow-2.10.5-build.0, composer-3-airflow-2.10.2-build.12, composer-3-airflow-2.9.3-build.19, composer-2.12.1-airflow-2.10.5, composer-2.12.0-airflow-2.10.2, composer-2.12.0-airflow-2.9.3` | `DataflowHook` | Available in 10.20.0. Versions: `composer-3-airflow-2.9.1-build.0, composer-3-airflow-2.7.3-build.9, composer-2.8.6-airflow-2.9.1, composer-2.8.6-airflow-2.7.3` |
| `DataprocScaleClusterOperator` | Removed in 15.0.0. Versions: `composer-3-airflow-2.9.3-build.23, composer-3-airflow-2.10.5-build.2, composer-2.13.0-airflow-2.10.5, composer-2.13.1-airflow-2.9.3` | `DataprocUpdateClusterOperator` | Available in 15.0.0. Versions: `composer-3-airflow-2.9.3-build.23, composer-3-airflow-2.10.5-build.2, composer-2.13.0-airflow-2.10.5, composer-2.13.1-airflow-2.9.3` |
| `DataprocSubmitHadoopJobOperator` | Removed in 11.0.0. Versions: `composer-3-airflow-2.10.5-build.0, composer-3-airflow-2.10.2-build.12, composer-3-airflow-2.9.3-build.19, composer-2.12.1-airflow-2.10.5, composer-2.12.0-airflow-2.10.2, composer-2.12.0-airflow-2.9.3` | `DataprocSubmitJobOperator` | Available in 1.0.0. Versions: `composer-3-*, composer-2-*` |
| `DataprocSubmitHiveJobOperator` | Removed in 11.0.0. Versions: `composer-3-airflow-2.10.5-build.0, composer-3-airflow-2.10.2-build.12, composer-3-airflow-2.9.3-build.19, composer-2.12.1-airflow-2.10.5, composer-2.12.0-airflow-2.10.2, composer-2.12.0-airflow-2.9.3` | `DataprocSubmitJobOperator` | Available in 1.0.0. Versions: `composer-3-*, composer-2-*` |
| `DataprocSubmitPigJobOperator` | Removed in 11.0.0. Versions: `composer-3-airflow-2.10.5-build.0, composer-3-airflow-2.10.2-build.12, composer-3-airflow-2.9.3-build.19, composer-2.12.1-airflow-2.10.5, composer-2.12.0-airflow-2.10.2, composer-2.12.0-airflow-2.9.3` | `DataprocSubmitJobOperator` | Available in 1.0.0. Versions: `composer-3-*, composer-2-*` |
| `DataprocSubmitPySparkJobOperator` | Removed in 11.0.0. Versions: `composer-3-airflow-2.10.5-build.0, composer-3-airflow-2.10.2-build.12, composer-3-airflow-2.9.3-build.19, composer-2.12.1-airflow-2.10.5, composer-2.12.0-airflow-2.10.2, composer-2.12.0-airflow-2.9.3` | `DataprocSubmitJobOperator` | Available in 1.0.0. Versions: `composer-3-*, composer-2-*` |
| `DataprocSubmitSparkJobOperator` | Removed in 11.0.0. Versions: `composer-3-airflow-2.10.5-build.0, composer-3-airflow-2.10.2-build.12, composer-3-airflow-2.9.3-build.19, composer-2.12.1-airflow-2.10.5, composer-2.12.0-airflow-2.10.2, composer-2.12.0-airflow-2.9.3` | `DataprocSubmitJobOperator` | Available in 1.0.0. Versions: `composer-3-*, composer-2-*` |
| `DataprocSubmitSparkSqlJobOperator` | Removed in 11.0.0. Versions: `composer-3-airflow-2.10.5-build.0, composer-3-airflow-2.10.2-build.12, composer-3-airflow-2.9.3-build.19, composer-2.12.1-airflow-2.10.5, composer-2.12.0-airflow-2.10.2, composer-2.12.0-airflow-2.9.3` | `DataprocSubmitJobOperator` | Available in 1.0.0. Versions: `composer-3-*, composer-2-*` |
| `DeleteExperimentRunOperator` | Deprecated in 18.1.0. Versions: `composer-3-airflow-2.10.5-build.22, composer-2.16.0-airflow-2.10.5` | `DeleteExperimentRunOperator` | Available in 21.0.0. Versions: `composer-3-airflow-3.1.7-build.11, composer-3-airflow-2.11.1-build.7, composer-2.17.4-airflow-2.11.1` |
| `GCSObjectExistenceAsyncSensor` | Removed in 11.0.0. Versions: `composer-3-airflow-2.10.5-build.0, composer-3-airflow-2.10.2-build.12, composer-3-airflow-2.9.3-build.19, composer-2.12.1-airflow-2.10.5, composer-2.12.0-airflow-2.10.2, composer-2.12.0-airflow-2.9.3` | `GCSObjectExistenceSensor` | Available in 8.12.0. Versions: `composer-3-*, composer-2.3.0-airflow-2.5.1, composer-2.3.0-airflow-2.4.3` |
| `GCSObjectsWtihPrefixExistenceSensor` | Removed in 7.0.0. Versions: `composer-3-*, composer-2.0.28-airflow-2.3.3` | `GCSObjectsWithPrefixExistenceSensor` | Available in 2.0.0. Versions: `composer-3-*, composer-2-*` |
| `GenerateFromCachedContentOperator` | Deprecated in 18.1.0. Versions: `composer-3-airflow-2.10.5-build.22, composer-2.16.0-airflow-2.10.5` | `GenAIGenerateContentOperator` | Available in 21.0.0. Versions: `composer-3-airflow-3.1.7-build.11, composer-3-airflow-2.11.1-build.7, composer-2.17.4-airflow-2.11.1` |
| `GenerateTextEmbeddingsOperator` | Removed in 13.0.0. Versions: `composer-3-airflow-2.10.5-build.0, composer-3-airflow-2.10.2-build.12, composer-3-airflow-2.9.3-build.19, composer-2.12.1-airflow-2.10.5, composer-2.12.0-airflow-2.10.2, composer-2.12.0-airflow-2.9.3` | `TextEmbeddingModelGetEmbeddingsOperator` | Available in 10.21.0. Versions: `composer-3-airflow-2.9.1-build.0, composer-3-airflow-2.7.3-build.9, composer-2.8.6-airflow-2.9.1, composer-2.8.6-airflow-2.7.3` |
| `GenerativeModelGenerateContentOperator` | Deprecated in 18.1.0. Versions: `composer-3-airflow-2.10.5-build.22, composer-2.16.0-airflow-2.10.5` | `GenAIGenerateContentOperator` | Available in 21.0.0. Versions: `composer-3-airflow-3.1.7-build.11, composer-3-airflow-2.11.1-build.7, composer-2.17.4-airflow-2.11.1` |
| `GKECustomResourceHook` | Removed in 11.0.0. Versions: `composer-3-airflow-2.10.5-build.0, composer-3-airflow-2.10.2-build.12, composer-3-airflow-2.9.3-build.19, composer-2.12.1-airflow-2.10.5, composer-2.12.0-airflow-2.10.2, composer-2.12.0-airflow-2.9.3` | `GKEKubernetesHook` | Available in 10.17.0. Versions: `composer-3-*, composer-2.7.1-airflow-2.7.3` |
| `GKEDeploymentHook` | Removed in 11.0.0. Versions: `composer-3-airflow-2.10.5-build.0, composer-3-airflow-2.10.2-build.12, composer-3-airflow-2.9.3-build.19, composer-2.12.1-airflow-2.10.5, composer-2.12.0-airflow-2.10.2, composer-2.12.0-airflow-2.9.3` | `GKEKubernetesHook` | Available in 10.17.0. Versions: `composer-3-*, composer-2.7.1-airflow-2.7.3` |
| `GKEJobHook` | Removed in 11.0.0. Versions: `composer-3-airflow-2.10.5-build.0, composer-3-airflow-2.10.2-build.12, composer-3-airflow-2.9.3-build.19, composer-2.12.1-airflow-2.10.5, composer-2.12.0-airflow-2.10.2, composer-2.12.0-airflow-2.9.3` | `GKEKubernetesHook` | Available in 10.17.0. Versions: `composer-3-*, composer-2.7.1-airflow-2.7.3` |
| `GKEPodAsyncHook` | Removed in 11.0.0. Versions: `composer-3-airflow-2.10.5-build.0, composer-3-airflow-2.10.2-build.12, composer-3-airflow-2.9.3-build.19, composer-2.12.1-airflow-2.10.5, composer-2.12.0-airflow-2.10.2, composer-2.12.0-airflow-2.9.3` | `GKEKubernetesAsyncHook` | Available in 10.17.0. Versions: `composer-3-*, composer-2.7.1-airflow-2.7.3` |
| `GKEPodHook` | Removed in 11.0.0. Versions: `composer-3-airflow-2.10.5-build.0, composer-3-airflow-2.10.2-build.12, composer-3-airflow-2.9.3-build.19, composer-2.12.1-airflow-2.10.5, composer-2.12.0-airflow-2.10.2, composer-2.12.0-airflow-2.9.3` | `GKEKubernetesHook` | Available in 10.17.0. Versions: `composer-3-*, composer-2.7.1-airflow-2.7.3` |
| `GoogleAnalyticsDataImportUploadOperator` | Removed in 11.0.0. Versions: `composer-3-airflow-2.10.5-build.0, composer-3-airflow-2.10.2-build.12, composer-3-airflow-2.9.3-build.19, composer-2.12.1-airflow-2.10.5, composer-2.12.0-airflow-2.10.2, composer-2.12.0-airflow-2.9.3` | `GoogleAnalyticsAdminCreateDataStreamOperator` | Available in 8.14.0. Versions: `composer-3-*, composer-2.3.0-airflow-2.5.1, composer-2.3.0-airflow-2.4.3` |
| `GoogleAnalyticsDeletePreviousDataUploadsOperator` | Removed in 11.0.0. Versions: `composer-3-airflow-2.10.5-build.0, composer-3-airflow-2.10.2-build.12, composer-3-airflow-2.9.3-build.19, composer-2.12.1-airflow-2.10.5, composer-2.12.0-airflow-2.10.2, composer-2.12.0-airflow-2.9.3` | `GoogleAnalyticsAdminDeleteDataStreamOperator` | Available in 8.14.0. Versions: `composer-3-*, composer-2.3.0-airflow-2.5.1, composer-2.3.0-airflow-2.4.3` |
| `GoogleAnalyticsGetAdsLinkOperator` | Removed in 11.0.0. Versions: `composer-3-airflow-2.10.5-build.0, composer-3-airflow-2.10.2-build.12, composer-3-airflow-2.9.3-build.19, composer-2.12.1-airflow-2.10.5, composer-2.12.0-airflow-2.10.2, composer-2.12.0-airflow-2.9.3` | `GoogleAnalyticsAdminGetGoogleAdsLinkOperator` | Available in 8.14.0. Versions: `composer-3-*, composer-2.3.0-airflow-2.5.1, composer-2.3.0-airflow-2.4.3` |
| `GoogleAnalyticsHook` | Removed in 11.0.0. Versions: `composer-3-airflow-2.10.5-build.0, composer-3-airflow-2.10.2-build.12, composer-3-airflow-2.9.3-build.19, composer-2.12.1-airflow-2.10.5, composer-2.12.0-airflow-2.10.2, composer-2.12.0-airflow-2.9.3` | `GoogleAnalyticsAdminHook` | Available in 8.14.0. Versions: `composer-3-*, composer-2.3.0-airflow-2.5.1, composer-2.3.0-airflow-2.4.3` |
| `GoogleAnalyticsListAccountsOperator` | Removed in 11.0.0. Versions: `composer-3-airflow-2.10.5-build.0, composer-3-airflow-2.10.2-build.12, composer-3-airflow-2.9.3-build.19, composer-2.12.1-airflow-2.10.5, composer-2.12.0-airflow-2.10.2, composer-2.12.0-airflow-2.9.3` | `GoogleAnalyticsAdminListAccountsOperator` | Available in 8.14.0. Versions: `composer-3-*, composer-2.3.0-airflow-2.5.1, composer-2.3.0-airflow-2.4.3` |
| `GoogleAnalyticsRetrieveAdsLinksListOperator` | Removed in 11.0.0. Versions: `composer-3-airflow-2.10.5-build.0, composer-3-airflow-2.10.2-build.12, composer-3-airflow-2.9.3-build.19, composer-2.12.1-airflow-2.10.5, composer-2.12.0-airflow-2.10.2, composer-2.12.0-airflow-2.9.3` | `GoogleAnalyticsAdminListGoogleAdsLinksOperator` | Available in 8.14.0. Versions: `composer-3-*, composer-2.3.0-airflow-2.5.1, composer-2.3.0-airflow-2.4.3` |
| `GoogleDisplayVideo360CreateQueryOperator` | Removed in 18.0.0. Versions: `composer-3-airflow-3.1.0-build.2, composer-3-airflow-2.10.5-build.17, composer-2.15.0-airflow-2.10.5` | `display_video.GoogleDisplayVideo360CreateSDFDownloadTaskOperator` | Available in 18.0.0. Versions: `composer-3-airflow-3.1.0-build.2, composer-3-airflow-2.10.5-build.17, composer-2.15.0-airflow-2.10.5` |
| `GoogleDisplayVideo360DeleteReportOperator` | Removed in 18.0.0. Versions: `composer-3-airflow-3.1.0-build.2, composer-3-airflow-2.10.5-build.17, composer-2.15.0-airflow-2.10.5` | SDF export task in v4 of the API | Available in 18.0.0. Versions: `composer-3-airflow-3.1.0-build.2, composer-3-airflow-2.10.5-build.17, composer-2.15.0-airflow-2.10.5` |
| `GoogleDisplayVideo360DownloadLineItemsOperator` | Removed in 18.0.0. Versions: `composer-3-airflow-3.1.0-build.2, composer-3-airflow-2.10.5-build.17, composer-2.15.0-airflow-2.10.5` | `display_video.GoogleDisplayVideo360CreateSDFDownloadTaskOperator` | Available in 18.0.0. Versions: `composer-3-airflow-3.1.0-build.2, composer-3-airflow-2.10.5-build.17, composer-2.15.0-airflow-2.10.5` |
| `GoogleDisplayVideo360DownloadReportV2Operator` | Removed in 18.0.0. Versions: `composer-3-airflow-3.1.0-build.2, composer-3-airflow-2.10.5-build.17, composer-2.15.0-airflow-2.10.5` | `display_video.GoogleDisplayVideo360SDFtoGCSOperator` | Available in 18.0.0. Versions: `composer-3-airflow-3.1.0-build.2, composer-3-airflow-2.10.5-build.17, composer-2.15.0-airflow-2.10.5` |
| `GoogleDisplayVideo360RunQueryOperator` | Removed in 18.0.0. Versions: `composer-3-airflow-3.1.0-build.2, composer-3-airflow-2.10.5-build.17, composer-2.15.0-airflow-2.10.5` | `display_video.GoogleDisplayVideo360CreateSDFDownloadTaskOperator` | Available in 18.0.0. Versions: `composer-3-airflow-3.1.0-build.2, composer-3-airflow-2.10.5-build.17, composer-2.15.0-airflow-2.10.5` |
| `GoogleDisplayVideo360RunQuerySensor` | Removed in 18.0.0. Versions: `composer-3-airflow-3.1.0-build.2, composer-3-airflow-2.10.5-build.17, composer-2.15.0-airflow-2.10.5` | SDF export task in v4 of the API | Available in 18.0.0. Versions: `composer-3-airflow-3.1.0-build.2, composer-3-airflow-2.10.5-build.17, composer-2.15.0-airflow-2.10.5` |
| `GoogleDisplayVideo360UploadLineItemsOperator` | Removed in 18.0.0. Versions: `composer-3-airflow-3.1.0-build.2, composer-3-airflow-2.10.5-build.17, composer-2.15.0-airflow-2.10.5` | `display_video.GoogleDisplayVideo360SDFtoGCSOperator` | Available in 18.0.0. Versions: `composer-3-airflow-3.1.0-build.2, composer-3-airflow-2.10.5-build.17, composer-2.15.0-airflow-2.10.5` |
| `LifeSciencesHook` | Removed in 17.0.0. Versions: `composer-3-airflow-2.10.5-build.12, composer-2.14.0-airflow-2.10.5` | Google Cloud Batch Operators' hook | Available in 17.0.0. Versions: `composer-3-airflow-2.10.5-build.12, composer-2.14.0-airflow-2.10.5` |
| `LifeSciencesLink` | Removed in 17.0.0. Versions: `composer-3-airflow-2.10.5-build.12, composer-2.14.0-airflow-2.10.5` | No replacement (API discontinued) | — |
| `LifeSciencesRunPipelineOperator` | Removed in 17.0.0. Versions: `composer-3-airflow-2.10.5-build.12, composer-2.14.0-airflow-2.10.5` | Google Cloud Batch Operators | Available in 17.0.0. Versions: `composer-3-airflow-2.10.5-build.12, composer-2.14.0-airflow-2.10.5` |
| `MLEngineAsyncHook` | Removed in 22.0.0. Versions: `composer-3-airflow-3.1.7-build.11, composer-3-airflow-2.11.1-build.7, composer-2.17.4-airflow-2.11.1` | `vertex_ai.ModelServiceHook` | Available in 22.0.0. Versions: `composer-3-airflow-3.1.7-build.11, composer-3-airflow-2.11.1-build.7, composer-2.17.4-airflow-2.11.1` |
| `MLEngineCreateModelOperator` | Removed in 19.0.0. Versions: `composer-3-airflow-2.10.5-build.22, composer-2.16.0-airflow-2.10.5` | corresponding VertexAI operator | Available in 19.0.0. Versions: `composer-3-airflow-2.10.5-build.22, composer-2.16.0-airflow-2.10.5` |
| `MLEngineCreateVersionOperator` | Removed in 15.0.0. Versions: `composer-3-airflow-2.9.3-build.23, composer-3-airflow-2.10.5-build.2, composer-2.13.0-airflow-2.10.5, composer-2.13.1-airflow-2.9.3` | `parent_model` parameter for VertexAI operators | Available in 15.0.0. Versions: `composer-3-airflow-2.9.3-build.23, composer-3-airflow-2.10.5-build.2, composer-2.13.0-airflow-2.10.5, composer-2.13.1-airflow-2.9.3` |
| `MLEngineDeleteModelOperator` | Removed in 15.0.0. Versions: `composer-3-airflow-2.9.3-build.23, composer-3-airflow-2.10.5-build.2, composer-2.13.0-airflow-2.10.5, composer-2.13.1-airflow-2.9.3` | `DeleteModelOperator` | Available in 15.0.0. Versions: `composer-3-airflow-2.9.3-build.23, composer-3-airflow-2.10.5-build.2, composer-2.13.0-airflow-2.10.5, composer-2.13.1-airflow-2.9.3` |
| `MLEngineDeleteVersionOperator` | Removed in 15.0.0. Versions: `composer-3-airflow-2.9.3-build.23, composer-3-airflow-2.10.5-build.2, composer-2.13.0-airflow-2.10.5, composer-2.13.1-airflow-2.9.3` | `DeleteModelVersionOperator` | Available in 15.0.0. Versions: `composer-3-airflow-2.9.3-build.23, composer-3-airflow-2.10.5-build.2, composer-2.13.0-airflow-2.10.5, composer-2.13.1-airflow-2.9.3` |
| `MLEngineGetModelOperator` | Removed in 15.0.0. Versions: `composer-3-airflow-2.9.3-build.23, composer-3-airflow-2.10.5-build.2, composer-2.13.0-airflow-2.10.5, composer-2.13.1-airflow-2.9.3` | `GetModelOperator` | Available in 15.0.0. Versions: `composer-3-airflow-2.9.3-build.23, composer-3-airflow-2.10.5-build.2, composer-2.13.0-airflow-2.10.5, composer-2.13.1-airflow-2.9.3` |
| `MLEngineHook` | Removed in 22.0.0. Versions: `composer-3-airflow-3.1.7-build.11, composer-3-airflow-2.11.1-build.7, composer-2.17.4-airflow-2.11.1` | `vertex_ai.ModelServiceHook` | Available in 22.0.0. Versions: `composer-3-airflow-3.1.7-build.11, composer-3-airflow-2.11.1-build.7, composer-2.17.4-airflow-2.11.1` |
| `MLEngineJobDetailsLink` | Removed in 22.0.0. Versions: `composer-3-airflow-3.1.7-build.11, composer-3-airflow-2.11.1-build.7, composer-2.17.4-airflow-2.11.1` | appropriate link from `airflow.providers.google.cloud.links.vertex_ai` | Available in 22.0.0. Versions: `composer-3-airflow-3.1.7-build.11, composer-3-airflow-2.11.1-build.7, composer-2.17.4-airflow-2.11.1` |
| `MLEngineJobSListLink` | Removed in 22.0.0. Versions: `composer-3-airflow-3.1.7-build.11, composer-3-airflow-2.11.1-build.7, composer-2.17.4-airflow-2.11.1` | appropriate link from `airflow.providers.google.cloud.links.vertex_ai` | Available in 22.0.0. Versions: `composer-3-airflow-3.1.7-build.11, composer-3-airflow-2.11.1-build.7, composer-2.17.4-airflow-2.11.1` |
| `MLEngineListVersionsOperator` | Removed in 15.0.0. Versions: `composer-3-airflow-2.9.3-build.23, composer-3-airflow-2.10.5-build.2, composer-2.13.0-airflow-2.10.5, composer-2.13.1-airflow-2.9.3` | `ListModelVersionsOperator` | Available in 15.0.0. Versions: `composer-3-airflow-2.9.3-build.23, composer-3-airflow-2.10.5-build.2, composer-2.13.0-airflow-2.10.5, composer-2.13.1-airflow-2.9.3` |
| `MLEngineManageModelOperator` | Removed in 15.0.0. Versions: `composer-3-airflow-2.9.3-build.23, composer-3-airflow-2.10.5-build.2, composer-2.13.0-airflow-2.10.5, composer-2.13.1-airflow-2.9.3` | `MLEngineCreateModelOperator`, `MLEngineGetModelOperator` | Available in 15.0.0. Versions: `composer-3-airflow-2.9.3-build.23, composer-3-airflow-2.10.5-build.2, composer-2.13.0-airflow-2.10.5, composer-2.13.1-airflow-2.9.3` |
| `MLEngineManageVersionOperator` | Removed in 15.0.0. Versions: `composer-3-airflow-2.9.3-build.23, composer-3-airflow-2.10.5-build.2, composer-2.13.0-airflow-2.10.5, composer-2.13.1-airflow-2.9.3` | `MLEngineCreateVersion`, `MLEngineSetDefaultVersion`, `MLEngineListVersions`, `MLEngineDeleteVersion` | Available in 15.0.0. Versions: `composer-3-airflow-2.9.3-build.23, composer-3-airflow-2.10.5-build.2, composer-2.13.0-airflow-2.10.5, composer-2.13.1-airflow-2.9.3` |
| `MLEngineModelLink` | Removed in 22.0.0. Versions: `composer-3-airflow-3.1.7-build.11, composer-3-airflow-2.11.1-build.7, composer-2.17.4-airflow-2.11.1` | `airflow.providers.google.cloud.links.vertex_ai.VertexAIModelLink` | Available in 22.0.0. Versions: `composer-3-airflow-3.1.7-build.11, composer-3-airflow-2.11.1-build.7, composer-2.17.4-airflow-2.11.1` |
| `MLEngineModelsListLink` | Removed in 22.0.0. Versions: `composer-3-airflow-3.1.7-build.11, composer-3-airflow-2.11.1-build.7, composer-2.17.4-airflow-2.11.1` | `airflow.providers.google.cloud.links.vertex_ai.VertexAIModelListLink` | Available in 22.0.0. Versions: `composer-3-airflow-3.1.7-build.11, composer-3-airflow-2.11.1-build.7, composer-2.17.4-airflow-2.11.1` |
| `MLEngineModelVersionDetailsLink` | Removed in 22.0.0. Versions: `composer-3-airflow-3.1.7-build.11, composer-3-airflow-2.11.1-build.7, composer-2.17.4-airflow-2.11.1` | `airflow.providers.google.cloud.links.vertex_ai.VertexAIModelLink` | Available in 22.0.0. Versions: `composer-3-airflow-3.1.7-build.11, composer-3-airflow-2.11.1-build.7, composer-2.17.4-airflow-2.11.1` |
| `MLEngineSetDefaultVersionOperator` | Removed in 15.0.0. Versions: `composer-3-airflow-2.9.3-build.23, composer-3-airflow-2.10.5-build.2, composer-2.13.0-airflow-2.10.5, composer-2.13.1-airflow-2.9.3` | `SetDefaultVersionOnModelOperator` | Available in 15.0.0. Versions: `composer-3-airflow-2.9.3-build.23, composer-3-airflow-2.10.5-build.2, composer-2.13.0-airflow-2.10.5, composer-2.13.1-airflow-2.9.3` |
| `MLEngineStartBatchPredictionJobOperator` | Removed in 15.0.0. Versions: `composer-3-airflow-2.9.3-build.23, composer-3-airflow-2.10.5-build.2, composer-2.13.0-airflow-2.10.5, composer-2.13.1-airflow-2.9.3` | `CreateBatchPredictionJobOperator` | Available in 15.0.0. Versions: `composer-3-airflow-2.9.3-build.23, composer-3-airflow-2.10.5-build.2, composer-2.13.0-airflow-2.10.5, composer-2.13.1-airflow-2.9.3` |
| `MLEngineStartTrainingJobOperator` | Removed in 15.0.0. Versions: `composer-3-airflow-2.9.3-build.23, composer-3-airflow-2.10.5-build.2, composer-2.13.0-airflow-2.10.5, composer-2.13.1-airflow-2.9.3` | `CreateCustomPythonPackageTrainingJobOperator` | Available in 15.0.0. Versions: `composer-3-airflow-2.9.3-build.23, composer-3-airflow-2.10.5-build.2, composer-2.13.0-airflow-2.10.5, composer-2.13.1-airflow-2.9.3` |
| `MLEngineStartTrainingJobTrigger` | Removed in 22.0.0. Versions: `composer-3-airflow-3.1.7-build.11, composer-3-airflow-2.11.1-build.7, composer-2.17.4-airflow-2.11.1` | appropriate trigger from `airflow.providers.google.cloud.triggers.vertex_ai` | Available in 22.0.0. Versions: `composer-3-airflow-3.1.7-build.11, composer-3-airflow-2.11.1-build.7, composer-2.17.4-airflow-2.11.1` |
| `MLEngineTrainingCancelJobOperator` | Removed in 15.0.0. Versions: `composer-3-airflow-2.9.3-build.23, composer-3-airflow-2.10.5-build.2, composer-2.13.0-airflow-2.10.5, composer-2.13.1-airflow-2.9.3` | `CancelCustomTrainingJobOperator` | Available in 15.0.0. Versions: `composer-3-airflow-2.9.3-build.23, composer-3-airflow-2.10.5-build.2, composer-2.13.0-airflow-2.10.5, composer-2.13.1-airflow-2.9.3` |
| `PromptLanguageModelOperator` | Removed in 13.0.0. Versions: `composer-3-airflow-2.10.5-build.0, composer-3-airflow-2.10.2-build.12, composer-3-airflow-2.9.3-build.19, composer-2.12.1-airflow-2.10.5, composer-2.12.0-airflow-2.10.2, composer-2.12.0-airflow-2.9.3` | `TextGenerationModelPredictOperator` | Available in 10.21.0. Versions: `composer-3-airflow-2.9.1-build.0, composer-3-airflow-2.7.3-build.9, composer-2.8.6-airflow-2.9.1, composer-2.8.6-airflow-2.7.3` |
| `PromptMultimodalModelOperator` | Removed in 13.0.0. Versions: `composer-3-airflow-2.10.5-build.0, composer-3-airflow-2.10.2-build.12, composer-3-airflow-2.9.3-build.19, composer-2.12.1-airflow-2.10.5, composer-2.12.0-airflow-2.10.2, composer-2.12.0-airflow-2.9.3` | `GenerativeModelGenerateContentOperator` | Available in 10.21.0. Versions: `composer-3-airflow-2.9.1-build.0, composer-3-airflow-2.7.3-build.9, composer-2.8.6-airflow-2.9.1, composer-2.8.6-airflow-2.7.3` |
| `PromptMultimodalModelWithMediaOperator` | Removed in 13.0.0. Versions: `composer-3-airflow-2.10.5-build.0, composer-3-airflow-2.10.2-build.12, composer-3-airflow-2.9.3-build.19, composer-2.12.1-airflow-2.10.5, composer-2.12.0-airflow-2.10.2, composer-2.12.0-airflow-2.9.3` | `GenerativeModelGenerateContentOperator` | Available in 10.21.0. Versions: `composer-3-airflow-2.9.1-build.0, composer-3-airflow-2.7.3-build.9, composer-2.8.6-airflow-2.9.1, composer-2.8.6-airflow-2.7.3` |
| `RunDataPipelineOperator` | Removed in 12.0.0. Versions: `composer-3-airflow-2.10.5-build.0, composer-3-airflow-2.10.2-build.12, composer-3-airflow-2.9.3-build.19, composer-2.12.1-airflow-2.10.5, composer-2.12.0-airflow-2.10.2, composer-2.12.0-airflow-2.9.3` | `DataflowRunPipelineOperator` | Available in 10.20.0. Versions: `composer-3-airflow-2.9.1-build.0, composer-3-airflow-2.7.3-build.9, composer-2.8.6-airflow-2.9.1, composer-2.8.6-airflow-2.7.3` |
| `SecretsManagerHook` | Removed in 11.0.0. Versions: `composer-3-airflow-2.10.5-build.0, composer-3-airflow-2.10.2-build.12, composer-3-airflow-2.9.3-build.19, composer-2.12.1-airflow-2.10.5, composer-2.12.0-airflow-2.10.2, composer-2.12.0-airflow-2.9.3` | `GoogleCloudSecretManagerHook` | Available in 10.18.0. Versions: `composer-3-airflow-2.7.3-build.6, composer-2.8.3-airflow-2.7.3` |
| `SupervisedFineTuningTrainOperator` | Deprecated in 18.1.0. Versions: `composer-3-airflow-2.10.5-build.22, composer-2.16.0-airflow-2.10.5` | `GenAISupervisedFineTuningTrainOperator` | Available in 21.0.0. Versions: `composer-3-airflow-3.1.7-build.11, composer-3-airflow-2.11.1-build.7, composer-2.17.4-airflow-2.11.1` |
| `TextEmbeddingModelGetEmbeddingsOperator` | Deprecated in 18.1.0. Versions: `composer-3-airflow-2.10.5-build.22, composer-2.16.0-airflow-2.10.5` | `GenAIGenerateEmbeddingsOperator` | Available in 21.0.0. Versions: `composer-3-airflow-3.1.7-build.11, composer-3-airflow-2.11.1-build.7, composer-2.17.4-airflow-2.11.1` |
| `TextGenerationModelPredictOperator` | Removed in 16.0.0. Versions: `composer-3-airflow-2.10.5-build.12, composer-2.14.0-airflow-2.10.5` | `GenerativeModelGenerateContentOperator` | Available in 16.0.0. Versions: `composer-3-airflow-2.10.5-build.12, composer-2.14.0-airflow-2.10.5` |
| `TranslationDatasetListLink` | Removed in 19.0.0. Versions: `composer-3-airflow-2.10.5-build.22, composer-2.16.0-airflow-2.10.5` | `TranslationDatasetsListLink` | Available in 16.0.0. Versions: `composer-3-airflow-2.10.5-build.12, composer-2.14.0-airflow-2.10.5` |
| `TranslationLegacyDatasetLink` | Removed in 19.0.0. Versions: `composer-3-airflow-2.10.5-build.22, composer-2.16.0-airflow-2.10.5` | `TranslationDatasetsListLink` | Available in 16.0.0. Versions: `composer-3-airflow-2.10.5-build.12, composer-2.14.0-airflow-2.10.5` |
| `TranslationLegacyModelLink` | Removed in 19.0.0. Versions: `composer-3-airflow-2.10.5-build.22, composer-2.16.0-airflow-2.10.5` | `TranslationModelLink` | Available in 16.0.0. Versions: `composer-3-airflow-2.10.5-build.12, composer-2.14.0-airflow-2.10.5` |
| `TranslationLegacyModelTrainLink` | Removed in 19.0.0. Versions: `composer-3-airflow-2.10.5-build.22, composer-2.16.0-airflow-2.10.5` | `TranslationModelsListLink` | Available in 16.0.0. Versions: `composer-3-airflow-2.10.5-build.12, composer-2.14.0-airflow-2.10.5` |

## Notes

- Source: https://docs.cloud.google.com/composer/docs/composer-3/write-dags (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Airflow 3: the operators table is kept as the source writes it. The "Airflow 3.0.0 (2025-04-22)" section of the Apache Airflow release notes (https://raw.githubusercontent.com/apache/airflow/3.0.2/RELEASE_NOTES.rst, retrieved 2026-11-28) says "**SubDag support has been removed** entirely, including the ``SubDagOperator``, related CLI and API interfaces. TaskGroups are now the recommended alternative for nested DAG structures." and list "Core ``EmailOperator``" with the replacement "Use ``EmailOperator`` from the ``smtp`` provider".
- Managed Service for Apache Airflow was formerly named Cloud Composer; this page is the Managed Airflow (Gen 3) version. The source also links the Gen 2 and Legacy Gen 1 versions of the page.
- The source also shows the DAG definition, operators and task-relationship snippets separately (not valid Python on their own), a `BashOperator` snippet and an `EmailOperator` snippet; they are left out here because the full example covers them.
- The BigQuery and failure-notification fragments are shown as `text` because they are partial snippets that depend on variables defined elsewhere in the source sample.
- Airflow 2 only: the full DAG and the failure-notification fragment pass `schedule_interval`. The Apache Airflow 3.0.0 release notes say "``schedule_interval`` and ``timetable`` are removed; use ``schedule`` exclusively." (https://raw.githubusercontent.com/apache/airflow/3.0.0/RELEASE_NOTES.rst, retrieved 2026-11-28); the argument was deprecated in Airflow 2.4.0 in favor of `schedule`. Managed Airflow (Gen 3) provides environments with Airflow 2 and Airflow 3 (https://docs.cloud.google.com/composer/docs/composer-versioning-overview, retrieved 2026-11-28), so run the example in an environment with Airflow 2, or pass `schedule=` instead of `schedule_interval=` in an environment with Airflow 3. Both are kept verbatim.
- Changes to the DAG implementation influence DAG scheduling and execution performance; the source points to the Scheduler troubleshooting and DAG troubleshooting pages.
- The source table rows are kept as written, including oddities such as the replacement of `AutoMLDeleteDatasetOperator` being `vertex_ai.dataset.ListDatasetsOperator`, a `DeleteExperimentRunOperator` row whose replacement has the same name, and the spelling `GCSObjectsWtihPrefixExistenceSensor`.
- Provider versions: `apache-airflow-providers-google` was upgraded to 23.0.0 and `apache-airflow-providers-cncf-kubernetes` to 11.1.0 for Airflow 3.3.1, 3.2.2 and 2.11.1 (release note December 9, 2026, https://docs.cloud.google.com/composer/docs/release-notes, retrieved 2026-12-24). See the changelogs: https://airflow.apache.org/docs/apache-airflow-providers-google/stable/changelog.html and https://airflow.apache.org/docs/apache-airflow-providers-cncf-kubernetes/stable/changelog.html. The source's operators table has no 23.0.0 rows (checked 2026-12-24).
- Source: https://docs.cloud.google.com/composer/docs/release-notes (release note December 9, 2026; retrieved 2026-12-24)

### DAG workflow guidelines

- Place custom Python libraries in a DAG's ZIP archive in a nested directory, not at the top level of the DAGs directory. Airflow only checks for DAGs in Python modules at the top level of the `dags/` folder and at the top level of a ZIP archive in the top-level `dags/` folder. If Airflow encounters a Python module in a ZIP archive that does not contain both `airflow` and `DAG` substrings, it stops processing the ZIP archive and returns only the DAGs found up to that point.
- For fault tolerance, do not define multiple DAG objects in the same Python module. Do not use SubDAGs; group tasks inside DAGs instead.
- Place files that are required at DAG parse time into the `dags/` folder, not the `data/` folder. Upload only the files that are necessary to interpret and execute DAGs into `/dags`.
- Implement unit tests for DAGs, test developed or modified DAGs, and verify that DAGs do not increase DAG parse times too much.
- Enable task retries. Setting maximum retries to `0` means that no retries are performed. The source recommends overriding the `default_task_retries` Airflow configuration option with a value other than `0` and optionally setting the `retries` parameter at the task level.
- For GPU tasks, create a separate GKE cluster with GPU machine nodes and use `GKEStartPodOperator`. Avoid running CPU- and memory-heavy tasks in the node pool where the Airflow schedulers, workers and web servers run; use `KubernetesPodOperator` or `GKEStartPodOperator`.
- Limit the number of DAG files in `/dags`: 100 files with 100 DAGs each is much more efficient than 10000 files with 1 DAG each, and 10000 DAG files could be deployed as 100 zip files with 100 DAG files each. With more than 10000 DAG files, generating DAGs programmatically (a single Python file that generates, for example, 20 or 100 DAG objects) might be a good option.
- Avoid deprecated Airflow operators (table above). Avoid `CloudLoggingHandler`: it overloads the environment's database and causes DAG failures with "server closed the connection unexpectedly" errors.

### FAQs

- Reuse code between DAG files by putting utility functions in a local Python library in the `dags/` folder; for dependencies between DAGs use `TriggerDagRunOperator` at the end of DAG A, a sensor when DAG B depends only on an artifact such as a Pub/Sub message, or merge closely integrated DAGs.
- Unique run IDs: return `str(uuid.uuid4())` in a `PythonOperator` (placed into XComs), or consider a DagRun-specific ID and Jinja macros.
- Each task should be an idempotent unit of work; do not encapsulate a multi-step workflow in a single task. Multiple DAGs can be generated from one Python module by placing them into the module's `globals()`.
- Limit concurrent tasks with Airflow pools defined in the Airflow web UI.
- `DockerOperator`: not recommended unless it launches containers on a remote Docker installation (not within an environment's cluster); use `KubernetesPodOperator` or `GKEStartPodOperator`; the page adds "we don't recommend launching pods into an environment's cluster, because this can lead to resource competition" (see the Source inconsistency line below). `SubDagOperator`: not recommended. For separate Python dependencies only, use `PythonVirtualenvOperator`.
- Template substitution occurs on Airflow workers just before the `pre_execute` function of an operator is called. Arguments that support Jinja2 templating are listed in the operator's `template_fields` (for example `BashOperator` supports `bash_command` and `env`).
- Source inconsistency: this page recommends `KubernetesPodOperator` or `GKEStartPodOperator` for CPU- and memory-heavy tasks ("Avoid running CPU- and memory-heavy tasks in the cluster's node pool where other Airflow components (schedulers, workers, web servers) are running. Instead, use KubernetesPodOperator or GKEStartPodOperator instead."), and in the `DockerOperator` item says "we don't recommend launching pods into an environment's cluster, because this can lead to resource competition". The Managed Airflow (Gen 3) KubernetesPodOperator page says that KubernetesPodOperator launches Pods into the cluster of your environment and that "Extra workloads that you run using KubernetesPodOperator scale independently from your environment" (https://docs.cloud.google.com/composer/docs/composer-3/use-kubernetes-pod-operator, retrieved 2026-11-28). Both statements are kept as written. For Gen 3, follow the KubernetesPodOperator page for Pods in the environment's cluster, and use `GKEStartPodOperator` when the Pods must run in a separate GKE cluster (for example GPU nodes).

## Related

- [manage-dags.md](./manage-dags.md)
- [schedule-and-trigger-dags.md](./schedule-and-trigger-dags.md)
- [test-dags.md](./test-dags.md)
- [install-python-dependencies.md](./install-python-dependencies.md)
- [manage-airflow-connections.md](./manage-airflow-connections.md)
