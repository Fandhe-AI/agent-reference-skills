---
source: https://docs.cloud.google.com/managed-spark/docs/tutorials/workflow-composer
---

# Tutorial: start a workflow template from a Managed Airflow DAG

Create a Managed Service for Apache Spark workflow template that runs a Spark Pi job, then create an Apache Airflow DAG that a Managed Airflow environment (Cloud Composer) uses to start the workflow on a schedule. Billable components: Managed Service for Apache Spark, Compute Engine and Managed Airflow (see the pricing calculator).

## Signature / Usage

### Create the `sparkpi` workflow template

```bash
gcloud dataproc workflow-templates create sparkpi \
    --region=us-central1
```

Add the Spark job; the `compute` step ID identifies the SparkPi job:

```bash
gcloud dataproc workflow-templates add-job spark \
    --workflow-template=sparkpi \
    --step-id=compute \
    --class=org.apache.spark.examples.SparkPi \
    --jars=file:///usr/lib/spark/examples/jars/spark-examples.jar \
    --region=us-central1 \
    -- 1000
```

Use a managed, single-node cluster; the service creates the cluster, runs the workflow, then deletes the cluster:

```bash
gcloud dataproc workflow-templates set-managed-cluster sparkpi \
    --cluster-name=sparkpi \
    --single-node \
    --region=us-central1
```

Confirm the template:

```bash
gcloud dataproc workflow-templates describe sparkpi --region=us-central1
```

### Set the Airflow variable

`ENVIRONMENT` is the Managed Airflow environment name, `LOCATION` its region and `PROJECT_ID` the project containing it:

```bash
gcloud composer environments run ENVIRONMENT --location LOCATION variables set -- project_id PROJECT_ID
```

### DAG (Airflow 2)

Save as `composer-dataproc-dag.py` and upload it to the environment's DAGs folder in Cloud Storage. It uses `DataprocInstantiateWorkflowTemplateOperator`. This is an Airflow 2 example: it uses `schedule_interval` and `airflow.utils.dates.days_ago`, which Airflow 3 removed (see Notes). The source shows it under an Airflow 2 tab.

```python
"""Example Airflow DAG that kicks off a Cloud Dataproc Template that runs a
Spark Pi Job.

This DAG relies on an Airflow variable
https://airflow.apache.org/docs/apache-airflow/stable/concepts/variables.html
* project_id - Google Cloud Project ID to use for the Cloud Dataproc Template.
"""

import datetime

from airflow import models
from airflow.providers.google.cloud.operators.dataproc import (
    DataprocInstantiateWorkflowTemplateOperator,
)
from airflow.utils.dates import days_ago

project_id = "{{var.value.project_id}}"


default_args = {
    # Tell airflow to start one day ago, so that it runs as soon as you upload it
    "start_date": days_ago(1),
    "project_id": project_id,
}

# Define a DAG (directed acyclic graph) of tasks.
# Any task you create within the context manager is automatically added to the
# DAG object.
with models.DAG(
    # The id you will see in the DAG airflow page
    "dataproc_workflow_dag",
    default_args=default_args,
    # The interval with which to schedule the DAG
    schedule_interval=datetime.timedelta(days=1),  # Override to match your needs
) as dag:
    start_template_job = DataprocInstantiateWorkflowTemplateOperator(
        # The task id of your job
        task_id="dataproc_workflow_dag",
        # The template id of your workflow
        template_id="sparkpi",
        project_id=project_id,
        # The region for the template
        region="us-central1",
    )
```

### Check workflow status

```bash
gcloud dataproc operations list \
    --region=us-central1 \
    --filter="labels.goog-dataproc-workflow-template-id=sparkpi"
```

## Notes

- Airflow 2 only: the DAG passes `schedule_interval`. The Apache Airflow 3.0.0 release notes say "``schedule_interval`` and ``timetable`` are removed; use ``schedule`` exclusively." (https://raw.githubusercontent.com/apache/airflow/3.0.0/RELEASE_NOTES.rst, retrieved 2026-11-28); the argument was deprecated in Airflow 2.4.0 in favor of `schedule`. Managed Airflow (Gen 3) provides environments with Airflow 2 and Airflow 3 (https://docs.cloud.google.com/composer/docs/composer-versioning-overview, retrieved 2026-11-28), so run the example in an environment with Airflow 2, or pass `schedule=` instead of `schedule_interval=` in an environment with Airflow 3. The DAG is kept verbatim.
- Airflow 2 only: the DAG imports `days_ago` from `airflow.utils.dates`. In Airflow 2.10.5 the function warns "Function `days_ago` is deprecated and will be removed in Airflow 3.0. You can achieve equivalent behavior with `pendulum.today('UTC').add(days=-N, ...)`" (https://raw.githubusercontent.com/apache/airflow/2.10.5/airflow/utils/dates.py, retrieved 2026-11-28), and `airflow.utils.dates` in Airflow 3.0.0 no longer defines it (https://raw.githubusercontent.com/apache/airflow/3.0.0/airflow-core/src/airflow/utils/dates.py, retrieved 2026-11-28), so the import fails in an environment with Airflow 3.
- Airflow variable: key `project_id`, value your Google Cloud project ID; set it in the Airflow UI under **Admin > Variables** or with the `gcloud composer environments run` command above.
- The DAG ID is `dataproc_workflow_dag`, the workflow template ID is `sparkpi` and the SparkPi job's step ID is `compute`. The schedule is `datetime.timedelta(days=1)` (override to match your needs).
- Check status in the Airflow web interface: open the DAG, then **Graph View**; a task with a red box around it has failed (**State: Failed**), a green box means success (**State: Success**).
- Clean up to avoid charges: delete the Managed Airflow environment and delete the workflow template. Try this tutorial in a disposable project first.
- The source also shows an Airflow 1 DAG (`airflow.contrib.operators.dataproc_operator`), console and Airflow UI steps, and the Workflows tab; they are omitted.
- Cloud Composer is now Managed Service for Apache Airflow ("Managed Airflow"); the gcloud group stays `composer`. Formerly Dataproc; the gcloud group stays `dataproc`.
- Source: https://docs.cloud.google.com/managed-spark/docs/tutorials/workflow-composer (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [overview.md](./overview.md)
- [use-workflows.md](./use-workflows.md)
- [workflow-schedule-solutions.md](./workflow-schedule-solutions.md)
