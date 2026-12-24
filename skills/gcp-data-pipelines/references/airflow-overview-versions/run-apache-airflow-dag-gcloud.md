---
source: https://docs.cloud.google.com/composer/docs/composer-3/run-apache-airflow-dag-gcloud
---

# Run an Apache Airflow DAG in Managed Airflow (Gen 3) with the gcloud CLI

Quickstart: enable the API, create an environment service account, create a Managed Airflow (Gen 3) environment, upload an example DAG to the environment's bucket, and inspect the DAG and its DAG runs with Google Cloud CLI.

## Signature / Usage

### Enable the API

```bash
gcloud services enable composer.googleapis.com
```

### Create an environment

Creates `example-environment` in `us-central1` with a Managed Airflow (Gen 3) image. Replace `ENVIRONMENT_SERVICE_ACCOUNT` with the service account you created for the environment.

Adapted (not in the official docs): the image is `composer-3-airflow-2.11.1-build.33` (the source uses `composer-3-airflow-3.3.1-build.16`), because the DAG and the `dags list-runs` command below are for Airflow 2.

```bash
gcloud composer environments create example-environment \
    --location us-central1 \
    --image-version composer-3-airflow-2.11.1-build.33 \
    --service-account ENVIRONMENT_SERVICE_ACCOUNT
```

### Create a DAG file (`quickstart.py`)

This is an Airflow 2 example: it uses `schedule_interval`, which Airflow 3 removed (see Notes). The environment created above uses `composer-3-airflow-2.11.1-build.33` (Airflow 2).

```python
import datetime

from airflow import models
from airflow.operators import bash

# If you are running Airflow in more than one time zone
# see https://airflow.apache.org/docs/apache-airflow/stable/timezone.html
# for best practices
YESTERDAY = datetime.datetime.now() - datetime.timedelta(days=1)

default_args = {
    "owner": "Composer Example",
    "depends_on_past": False,
    "email": [""],
    "email_on_failure": False,
    "email_on_retry": False,
    "retries": 1,
    "retry_delay": datetime.timedelta(minutes=5),
    "start_date": YESTERDAY,
}

with models.DAG(
    "composer_quickstart",
    catchup=False,
    default_args=default_args,
    schedule_interval=datetime.timedelta(days=1),
) as dag:
    # Print the dag_run id from the Airflow logs
    print_dag_run_conf = bash.BashOperator(
        task_id="print_dag_run_conf", bash_command="echo {{ dag_run.id }}"
    )
```

### Upload the DAG to the environment's `/dags` folder

```bash
gcloud composer environments storage dags import \
--environment example-environment --location us-central1 \
--source quickstart.py
```

### List DAGs (runs the Airflow CLI `dags list`)

```bash
gcloud composer environments run example-environment \
--location us-central1 \
dags list
```

### List DAG runs

Airflow 2 command: in Airflow 3, `dag_id` of `dags list-runs` is a positional argument instead of `--dag-id` (see Notes). The environment created above uses Airflow 2.

```bash
gcloud composer environments run example-environment \
--location us-central1 \
dags list-runs -- --dag-id composer_quickstart
```

### Read task logs from Cloud Logging for one DAG run

```bash
gcloud logging read \
--format="value(textPayload)" \
--order=asc \
"resource.type=cloud_composer_environment \
resource.labels.location=us-central1 \
resource.labels.environment_name=example-environment \
labels.workflow=composer_quickstart \
(labels.\"execution-date\"=\"RUN_ID\")"
```

## Options / Props

### IAM roles needed for the quickstart (granted to you on the project)

| Purpose | Role |
|---------|------|
| Assign IAM roles and permissions | Project IAM Admin (`roles/resourcemanager.projectIamAdmin`) |
| Create a service account for the environment | Create Service Accounts (`roles/iam.serviceAccountCreator`) |
| View, create and manage the environment | Environment and Storage Object Administrator (`roles/composer.environmentAndStorageObjectAdmin`) and Service Account User (`roles/iam.serviceAccountUser`) |
| View logs | Logs Viewer (`roles/logging.viewer`) |
| Enable APIs | `serviceusage.services.enable` permission (Owner role `roles/owner`, or Service Usage Admin `roles/serviceusage.serviceUsageAdmin`) |

### Environment service account

| Item | Value |
|------|-------|
| Required role for the environment's service account | Composer Worker (`composer.worker`; role ID `roles/composer.worker`) |

## Notes

- Source: https://docs.cloud.google.com/composer/docs/composer-3/run-apache-airflow-dag-gcloud (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Airflow 2 only: `dags list-runs -- --dag-id composer_quickstart`. The "Airflow 3.0.0 (2025-04-22)" section of the Apache Airflow release notes (https://raw.githubusercontent.com/apache/airflow/3.0.2/RELEASE_NOTES.rst, retrieved 2026-11-28) lists under "Removed CLI Flags and Commands": "Changing ``dag_id`` from flag (``-d``, ``--dag-id``) to a positional argument in the ``dags list-runs`` CLI command." The command is kept verbatim.
- Airflow 2 only: the DAG passes `schedule_interval`. The Apache Airflow 3.0.0 release notes say "``schedule_interval`` and ``timetable`` are removed; use ``schedule`` exclusively." (https://raw.githubusercontent.com/apache/airflow/3.0.0/RELEASE_NOTES.rst, retrieved 2026-11-28); the argument was deprecated in Airflow 2.4.0 in favor of `schedule`. Managed Airflow (Gen 3) provides environments with Airflow 2 and Airflow 3 (https://docs.cloud.google.com/composer/docs/composer-versioning-overview, retrieved 2026-11-28), so run the example in an environment with Airflow 2, or pass `schedule=` instead of `schedule_interval=` in an environment with Airflow 3. The DAG is kept verbatim.
- The approximate time to create an environment is 25 minutes. Airflow schedules only DAGs located in the `/dags` folder of the environment's bucket; it can take a few minutes for a new DAG to become available. The `airflow_monitoring` DAG is used by Managed Airflow to monitor the health of the environment.
- The environment service account is not a user account; the environment uses it for most operations. Grant it the Composer Worker role (the predefined role ID is `roles/composer.worker`; the source writes `composer.worker`).
- The DAG has `start_date` set to yesterday, so Airflow immediately runs a DAG run to catch up with the schedule. The `tasks states-for-dag-run` Airflow CLI command returns the status of individual tasks. The Airflow CLI has no command to view task logs; use the DAG UI, the Airflow UI, or Cloud Logging.
- Source inconsistencies: the prose says the DAG is named `composer_sample_dag` while the code and commands use `composer_quickstart`; the example output lists the DAG file as `dag-quickstart-af2.py` while the file you upload is `quickstart.py`; and the `RUN_ID` replacement text refers to the output of `tasks states-for-dag-run`, which is not shown on the page, while the `run_id` value (for example `2024-02-17T15:38:38.969307+00:00`) appears in the `dags list-runs` output. The code is kept as written.
- Permissive: the source names the Owner role (`roles/owner`) as one way to have the `serviceusage.services.enable` permission; Owner is a basic role on the whole project, and the source also names the Service Usage Admin role (`roles/serviceusage.serviceUsageAdmin`) for this permission.
- Clean up: delete the environment (the source shows the Console path), then delete its bucket separately, because deleting the environment does not delete the bucket (for example `us-central1-example-environ-c1616fe8-bucket`). Alternatively delete the project. Try this in a disposable project first.
- Adapted from the official docs: the source creates the environment with `composer-3-airflow-3.3.1-build.16` (retrieved 2026-12-24) but still passes `schedule_interval` in the DAG and `--dag-id` to `dags list-runs`, both removed in Airflow 3. The command here uses `composer-3-airflow-2.11.1-build.33`, the latest Airflow 2 build in the December 17, 2026 release note (https://docs.cloud.google.com/composer/docs/release-notes); check the current image list at https://docs.cloud.google.com/composer/docs/composer-versions.
- Source: https://docs.cloud.google.com/composer/docs/composer-3/run-apache-airflow-dag-gcloud (retrieved 2026-12-24): image version of the create command.
- The source also shows Console steps, example command output, and links to a Console quickstart and Terraform environment creation.
- Naming: Managed Service for Apache Airflow was formerly Cloud Composer; the gcloud group stays `composer`.

## Related

- [composer-overview.md](./composer-overview.md)
- [environment-architecture.md](./environment-architecture.md)
- [composer-versioning-overview.md](./composer-versioning-overview.md)
