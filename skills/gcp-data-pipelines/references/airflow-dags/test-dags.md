---
source: https://docs.cloud.google.com/composer/docs/composer-3/test-dags
---

# Test Airflow DAGs

How to test DAGs before deploying them to production by running Airflow CLI sub-commands in a test Managed Service for Apache Airflow environment: create a `data/test` copy, check for syntax errors, check for task errors, and update and test a deployed DAG.

## Signature / Usage

### Create a test directory

Copy the DAGs from the environment's bucket `dags` folder to a `data/test` folder in the same bucket (the source recommends putting test DAGs in `data/test`). `BUCKET_NAME` is the name of the bucket associated with the environment. Example from the source:

```bash
gcloud storage cp gs://us-central1-example-environment-a12bc345-bucket/dags \
  gs://us-central1-example-environment-a12bc345-bucket/data/test --recursive
```

### Check for syntax errors

Airflow 2 procedure: `--subdir` is not available in Airflow 3 (see Notes).

```bash
gcloud composer environments run \
  ENVIRONMENT_NAME \
  --location ENVIRONMENT_LOCATION \
  dags list -- --subdir /home/airflow/gcs/data/test
```

### Check for task errors

Airflow 2 procedure: `--subdir` is not available in Airflow 3 (see Notes).

```bash
gcloud composer environments run \
  ENVIRONMENT_NAME \
  --location ENVIRONMENT_LOCATION \
  tasks test -- --subdir /home/airflow/gcs/data/test \
  DAG_ID TASK_ID \
  DAG_EXECUTION_DATE
```

Example:

```bash
gcloud composer environments run \
  example-environment \
  --location us-central1 \
  tasks test -- --subdir /home/airflow/gcs/data/test \
  hello_world print_date 2021-04-22
```

### Keep deployment and production environments in sync

Ensure consistent configuration (environment variables, PyPI packages) and consistent DAG arguments; to avoid hard-coding, use Airflow macros and variables.

Adapted (not in the official docs): added `--location LOCATION`, which the source example omits; the gcloud 593.0.0 help sets the environment's location with `--location` (or the `composer/location` property).

```bash
gcloud composer environments run test-environment-name \
  --location LOCATION \
  variables set -- DATA_ENDPOINT_KEY DATA_ENDPOINT_VALUE
```

### Update and test a deployed DAG

1. Copy the deployed DAG that you want to update to `data/test`.
2. Update the DAG.
3. Test the DAG: check for syntax errors, then check for task-specific errors.
4. Make sure the DAG runs successfully.
5. Turn off the DAG in your test environment (Airflow UI > DAGs page; if the DAG runs constantly, turn it off; to expedite outstanding tasks, click the task and **Mark Success**).
6. Deploy the DAG to your production environment: turn off the DAG there, then upload the updated DAG to the `dags/` folder.

## Options / Props

| Placeholder | Description |
|-------------|-------------|
| `ENVIRONMENT_NAME` | Name of the environment |
| `ENVIRONMENT_LOCATION` | Region where the environment is located |
| `DAG_ID` | ID of the DAG |
| `TASK_ID` | ID of the task |
| `DAG_EXECUTION_DATE` | Execution date of the DAG, used for templating. Regardless of the date you specify, the DAG runs immediately |

## Notes

- Source: https://docs.cloud.google.com/composer/docs/composer-3/test-dags (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Airflow 2 only: the `dags list` and `tasks test` commands load DAGs from `data/test` with `--subdir`. The Apache Airflow 3 upgrade guide lists, among "capabilities which were deprecated in Airflow 2.x" that "are not available in Airflow 3": "**Subdir**: Used as an argument on many CLI commands, ``--subdir`` or ``-S`` has been superseded by DAG bundles" (https://raw.githubusercontent.com/apache/airflow/3.0.0/airflow-core/docs/installation/upgrading_to_airflow3.rst, retrieved 2026-11-28); the Airflow 3.0.0 CLI definition has no `--subdir` argument (https://raw.githubusercontent.com/apache/airflow/3.0.0/airflow-core/src/airflow/cli/cli_config.py, retrieved 2026-11-28). The twins for this skill show no Airflow 3 procedure for testing DAGs from `data/test`; Managed Airflow lists "DAG bundles (other than LocalDagBundle)" as "Not yet supported in Airflow 3" (https://docs.cloud.google.com/composer/docs/composer-versioning-overview, retrieved 2026-11-28).
- Managed Service for Apache Airflow was formerly named Cloud Composer. The source banner says: "This page is not yet revised for Managed Airflow (Gen 3) and displays content for Managed Airflow (Gen 2)." The Composer Local Development CLI tool section in the source is described for Managed Airflow (Gen 2).
- Running a single task instance locally lets you view the log output and check for syntax and task errors. Testing locally does not check dependencies or communicate status to the database.
- Because Airflow does not provide strong DAG isolation, the source recommends separate production and test environments. For integration tests from different GitHub branches, use unique task names (for example prefix task IDs with the branch name); one way to signal DAG run success is to write into a file in a Cloud Storage folder and check it in your own integration tests.
- DAGs added to the `data/` folder are not picked up automatically by the Airflow scheduler or web server. Each contributor can have a subdirectory in `data/` for development and run `gcloud composer environments run` with the `tasks test` sub-command and the `--subdir` flag (for example `/home/airflow/gcs/data/alice_dev`; Airflow 2 only, see above); that source example is not repeated here because it duplicates the block above.
- For authentication the source recommends service accounts, and for access control IAM and Managed Airflow roles and permissions.
- Example with the `gs://` prefix is used for `gcloud storage cp` because the generic source block writes `BUCKET_NAME/dags` without it. `gcloud storage` is not covered by the gcloud help available for verification.
- Adapted from the official docs: the source example is `gcloud composer environments run test-environment-name \` followed by `variables set -- DATA_ENDPOINT_KEY DATA_ENDPOINT_VALUE`, without `--location`; `--location LOCATION` was added. The help for `gcloud composer environments run` takes the location from `--location`, a fully specified environment name, or the `composer/location` property.
- The Airflow CLI commands run against the test environment; use a disposable project or test environment for experiments.

## Related

- [write-dags.md](./write-dags.md)
- [manage-dags.md](./manage-dags.md)
- [schedule-and-trigger-dags.md](./schedule-and-trigger-dags.md)
