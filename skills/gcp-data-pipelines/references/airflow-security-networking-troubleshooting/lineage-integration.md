---
source: https://docs.cloud.google.com/composer/docs/composer-3/lineage-integration
---

# Data lineage integration in Managed Airflow

Managed Airflow (Gen 3) uses the `apache-airflow-providers-openlineage` package to send lineage events to the Data Lineage API (a Knowledge Catalog feature). Integration is enabled per environment, is on automatically at creation when conditions are met, and supports automatic events from supported operators plus custom `inlets` / `outlets`.

## Signature / Usage

### Enable data lineage integration

```bash
gcloud composer environments update ENVIRONMENT_NAME \
    --location LOCATION \
    --enable-cloud-data-lineage-integration
```

Example:

```bash
gcloud composer environments update example-environment \
    --location us-central1 \
    --enable-cloud-data-lineage-integration
```

### Disable data lineage integration

```bash
gcloud composer environments update ENVIRONMENT_NAME \
    --location LOCATION \
    --disable-cloud-data-lineage-integration
```

Example:

```bash
gcloud composer environments update example-environment \
    --location us-central1 \
    --disable-cloud-data-lineage-integration
```

### Automatic lineage from a supported operator

Adapted (not in the official docs): the `destinationTable` keys are `projectId`, `datasetId` and `tableId` (the BigQuery Jobs API field names) instead of `project_id`, `dataset_id` and `table_id` (see Notes).

```text
task = BigQueryInsertJobOperator(
    task_id='snapshot_task',
    dag=dag,
    location='<dataset-location>',
    configuration={
        'query': {
            'query': 'SELECT * FROM dataset.tableA',
            'useLegacySql': False,
            'destinationTable': {
                'projectId': 'example-project',
                'datasetId': 'dataset',
                'tableId': 'tableB',
            },
        }
    },
)
```

### Custom lineage events with inlets and outlets

The source block starts with these imports and a `...` elision; the task definitions follow as a second contiguous run.

```python
from airflow.composer.data_lineage.entities import BigQueryTable
from airflow.lineage import AUTO
```

```text
bash_task = BashOperator(
    task_id="bash_task",
    dag=dag,
    bash_command="sleep 0",
    inlets=[
        BigQueryTable(
            project_id="example-project",
            dataset_id="dataset",
            table_id="table1",
        )
    ],
    outlets=[
        BigQueryTable(
            project_id="example-project",
            dataset_id="dataset",
            table_id="table2",
        )
    ],
)


def _python_task(task):
    print("Python task")


python_task = PythonOperator(
    task_id="python_task",
    dag=dag,
    python_callable=_python_task,
    inlets=[
        AUTO,
        BigQueryTable(
            project_id="example-project",
            dataset_id="dataset",
            table_id="table3",
        ),
    ],
    outlets=[
        BigQueryTable(
            project_id="example-project",
            dataset_id="dataset",
            table_id="table4",
        )
    ],
)

bash_task >> python_task
```

## Options / Props

### Conditions for automatic enablement at environment creation

| Condition | Detail |
|-----------|--------|
| Data Lineage API enabled | In the project, see Knowledge Catalog documentation |
| No custom Lineage Backend | A custom Airflow Lineage Backend must not be configured |

### Custom event parameters

| Operator | Parameter |
|----------|-----------|
| BashOperator | `inlets` or `outlets` in the task definition |
| PythonOperator | `task.inlets` or `task.outlets` in the task definition |
| Any | `AUTO` for `inlets` sets it equal to the `outlets` of its upstream task |

### Required permissions and quotas

| Item | Detail |
|------|--------|
| IAM | All required data lineage permissions are in `roles/composer.worker` (the required role for environment service accounts) |
| Quota | Emitted traffic is subject to Data Lineage API quotas; Managed Airflow consumes Write quota |
| Events | RPC call when an Airflow task starts or finishes and when a DAG run starts or finishes |

## Notes
- Corrected from the official docs: the source's `BigQueryInsertJobOperator` example writes `'destinationTable': {'project_id': ..., 'dataset_id': ..., 'table_id': ...}`. `configuration` is a BigQuery job configuration, and the `TableReference` of `destinationTable` has the fields `projectId`, `datasetId` and `tableId` in the BigQuery `v2` Discovery document, so the example here uses those keys. The `BigQueryTable(project_id=..., dataset_id=..., table_id=...)` entity in the custom lineage example below is a different object and keeps its arguments as written.

- Source: https://docs.cloud.google.com/composer/docs/composer-3/lineage-integration (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Managed Airflow is the new name of Cloud Composer; this is the Managed Airflow (Gen 3) page (Managed Airflow (Gen 2) has a separate page; Legacy Gen 1 has none). Knowledge Catalog is the product documented by the `gcp-knowledge-catalog` skill (lineage browsing and the Data Lineage API).
- Data lineage is available only in regions where Knowledge Catalog supports data lineage. The preinstalled `apache-airflow-providers-openlineage` is recommended; installing another version can change the supported operators.
- After the Data Lineage API is enabled, Knowledge Catalog automatically starts ingesting lineage for BigQuery, Cloud Data Fusion and Managed Service for Apache Spark, even without a Managed Airflow environment with lineage integration. Ingestion can be controlled per product (see the Knowledge Catalog "control ingestion" docs).
- Disabling integration in an environment does not disable the Data Lineage API; disable the API as well to stop lineage reporting for the project.
- Performance: lineage is reported at the end of task execution and takes on average about 1-2 seconds; tasks do not fail if lineage reporting fails. Costs increase slightly because of the extra time. Lineage has its own pricing (see the data lineage considerations page).
- Compliance support varies (for example VPC Service Controls); review the feature considerations of both Managed Airflow and data lineage before use.
- Check operator support in the provider changelog (for example BigQueryToBigQueryOperator supports OpenLineage from `apache-airflow-providers-google` version 11.0.0), the preinstalled package list for your image version, and the Supported classes page of `apache-airflow-providers-openlineage`.
- Troubleshooting: confirm the Data Lineage API is enabled, the integration is enabled in the environment, the operator is supported, and check the lineage logs linked on the Environment configuration page.
- Custom events are for operators that are not supported for automated lineage reporting. The `...` elision in the source block is why the example is split into two fences.
- The `BigQueryInsertJobOperator` task and the `bash_task` / `python_task` definitions are fragments of a DAG file: `dag`, the operator classes and their imports are not shown in the source, so they are tagged `text`.
- The source also shows Console steps and lineage graph screenshots.

## Related

- [access-control.md](./access-control.md)
- [monitor-environments.md](./monitor-environments.md)
