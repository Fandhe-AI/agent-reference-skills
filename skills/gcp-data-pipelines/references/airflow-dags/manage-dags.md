---
source: https://docs.cloud.google.com/composer/docs/composer-3/manage-dags
---

# Manage DAGs in a Managed Airflow environment

How to find the Cloud Storage bucket of a Managed Service for Apache Airflow (Gen 3) environment and how to add, update, re-parse and delete DAGs. The environment synchronizes DAGs from the bucket's `/dags` folder to Airflow components such as workers and schedulers.

## Signature / Usage

### Get the address of the environment's bucket

```bash
gcloud composer environments describe ENVIRONMENT_NAME \
    --location LOCATION \
    --format="get(config.dagGcsPrefix)"
```

Replace `ENVIRONMENT_NAME` with the name of the environment and `LOCATION` with the region where the environment is located. Example from the source:

```bash
gcloud beta composer environments describe example-environment \
    --location us-central1 \
    --format="get(config.dagGcsPrefix)"
```

Via the API, construct an `environments.get` request; `dagGcsPrefix` in `EnvironmentConfig` is the address of the bucket.

```text
GET https://composer.googleapis.com/v1/projects/example-project/
locations/us-central1/environments/example-environment
```

With Python (google-auth and requests):

Adapted (not in the official docs): the three variable assignments (`project_id`, `location`, `composer_environment`) are uncommented, because the URL is built from them and the source leaves them commented out (undefined names).

```python
import google.auth
import google.auth.transport.requests

# Authenticate with Google Cloud.
# See: https://cloud.google.com/docs/authentication/getting-started
credentials, _ = google.auth.default(
    scopes=["https://www.googleapis.com/auth/cloud-platform"]
)
authed_session = google.auth.transport.requests.AuthorizedSession(credentials)

project_id = 'YOUR_PROJECT_ID'
location = 'us-central1'
composer_environment = 'YOUR_COMPOSER_ENVIRONMENT_NAME'

environment_url = (
    "https://composer.googleapis.com/v1beta1/projects/{}/locations/{}"
    "/environments/{}"
).format(project_id, location, composer_environment)
response = authed_session.request("GET", environment_url)
environment_data = response.json()

# Print the bucket name from the response body.
print(environment_data["config"]["dagGcsPrefix"])
```

### Add or update a DAG

Move the Python `.py` file for the DAG to the `/dags` folder in the environment's bucket.

```bash
gcloud composer environments storage dags import \
    --environment ENVIRONMENT_NAME \
    --location LOCATION \
    --source="LOCAL_FILE_TO_UPLOAD"
```

Replace `LOCAL_FILE_TO_UPLOAD` with the Python `.py` file for the DAG. Example:

```bash
gcloud composer environments storage dags import \
    --environment example-environment \
    --location us-central1 \
    --source="example_dag.py"
```

### Update a DAG that has active DAG runs

- All currently executing tasks finish using the original DAG file.
- All tasks that are scheduled but are not currently running use the updated DAG file.
- All tasks that are no longer present in the updated DAG file are marked as removed.

### Update DAGs that run on a frequent schedule

1. Pause the DAG in the Airflow UI.
2. Upload an updated DAG file.
3. Wait until you see the updates in the Airflow UI (the DAG was parsed by the scheduler and updated in the Airflow database). This does not guarantee that Airflow workers have the updated version, because DAG files are synced independently for schedulers and workers.
4. Optionally extend the waiting time; synchronization happens several times per minute and, in a healthy environment, waiting about 20-30 seconds is enough for all workers to sync.
5. Optionally inspect worker logs: in the environment's **Logs** tab go to **Composer logs** > **Infrastructure** > **Cloud Storage sync** and look for the most recent `Syncing dags directory` item after the upload, followed by a `Finished syncing` item.
6. Un-pause the DAG.

### Delete a DAG in your environment

Remove the Python `.py` file for the DAG from the environment's `/dags` folder.

```bash
gcloud composer environments storage dags delete \
    --environment ENVIRONMENT_NAME \
    --location LOCATION \
    DAG_FILE
```

Replace `DAG_FILE` with the Python `.py` file for the DAG. Example:

```bash
gcloud composer environments storage dags delete \
    --environment example-environment \
    --location us-central1 \
    example_dag.py
```

### Remove a DAG from the Airflow UI

Deleting a DAG file does not remove the DAG metadata from the Airflow UI. In the Airflow UI click **Delete DAG**, or run:

```bash
gcloud composer environments run ENVIRONMENT_NAME \
  --location LOCATION \
  dags delete -- DAG_NAME
```

Replace `DAG_NAME` with the name of the DAG to delete.

## Options / Props

| Item | Value from the source |
|------|-----------------------|
| Propagation of DAG changes to Airflow | Within 3-5 minutes ("Before you begin") |
| Sync and re-parse delay after upload | Approximately 1-2 minutes; depends on the number of files in `/dags` and on the resources available to Airflow components |
| Worker sync in a healthy environment | About 20-30 seconds |
| DAG parsing | Happens automatically shortly after the DAG is synchronized to the DAG processor |

## Notes

- Source: https://docs.cloud.google.com/composer/docs/composer-3/manage-dags (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Managed Service for Apache Airflow was formerly named Cloud Composer; this is the Managed Airflow (Gen 3) version of the page.
- The twin gives two timings for propagation: "Changes to DAG propagate to Airflow within 3-5 minutes" and a sync and re-parse delay of "approximately 1-2 minutes". Both are kept as written.
- Because Airflow does not provide strong DAG isolation, the source recommends separate production and test environments. The account needs enough permissions to manage DAGs.
- Manual re-parse (for example from the Airflow UI) re-parses the current version of the DAG available to the DAG processor, which might not be the latest uploaded version. Use it only if parsing times are long, for example with a large number of files or a long `min_file_process_interval`.
- The Python sample builds the URL with API version `v1beta1`, while the REST prose in the source links `v1`; the sample is kept verbatim.
- The second `describe` example uses `gcloud beta`, as written in the source; the GA command takes the same flags in gcloud 593.0.0.
- Corrected from the official docs: the Python sample wrote the variables as comments (`# project_id = 'YOUR_PROJECT_ID'`, `# location = 'us-central1'`, `# composer_environment = 'YOUR_COMPOSER_ENVIRONMENT_NAME'`) and then used them in `.format(project_id, location, composer_environment)`.
- Deleting DAG files and deleting DAG metadata removes them from the environment; try these commands in a disposable project or test environment first.
- The source also shows Console steps and the Airflow UI.

## Related

- [write-dags.md](./write-dags.md)
- [test-dags.md](./test-dags.md)
- [schedule-and-trigger-dags.md](./schedule-and-trigger-dags.md)
