---
source: https://docs.cloud.google.com/composer/docs/composer-3/manage-airflow-connections
---

# Manage Airflow connections

How to store Airflow connections in Secret Manager (recommended) or in Airflow for a Managed Service for Apache Airflow (Gen 3) environment, check that Airflow reads them correctly, and use them from DAGs.

## Signature / Usage

### Add a connection in Secret Manager

The source recommends storing connections in Secret Manager instead of in Airflow or directly in DAGs. Configure Secret Manager for the environment, then add a secret whose name matches the connection pattern, for example `airflow-connections-example_connection`; in DAGs use the name without the prefix (`example_connection`). The secret value is the JSON representation of the connection:

```json
{
  "conn_type": "mysql",
  "host": "example.com",
  "login": "login",
  "password": "password",
  "port": "9000"
}
```

Alternatively the value is the URI representation, which must be URL-encoded (a password with a space is encoded as `%20`), for example `mysql://login:secret%20password@example.com:9000`.

### Add a connection in Airflow (Airflow CLI)

```bash
gcloud composer environments run ENVIRONMENT_NAME \
  --location LOCATION \
  connections add -- \
    --conn-type "mysql" \
    --conn-host "example.com" \
    --conn-port "9000" \
    --conn-login "login" \
    --conn-password "password" \
    example_connection
```

### Check that Airflow reads a connection

Replace `CONNECTION_NAME` with the connection name; for a connection stored in Secret Manager use the name without the prefix (for example `example_connection` instead of `airflow-connections-example_connection_json`).

```bash
gcloud composer environments run ENVIRONMENT_NAME \
    --location LOCATION \
    connections get \
    -- CONNECTION_NAME
```

Example:

```bash
gcloud composer environments run example-environment \
    --location us-central1 \
    connections get \
    -- example_connection -o json
```

### Use a connection in a DAG

Use the name of the connection without the Secret Manager prefix, or the name as defined in Airflow. If a default connection is stored in Secret Manager, the connection name can be omitted (for example `S3ToGCSOperator` uses `aws_default` by default, which can be stored in a secret named `airflow-connections-aws_default`).

```text
transfer_dir_from_s3 = S3ToGCSOperator(
    task_id='transfer_dir_from_s3',
    aws_conn_id='aws_s3',
    prefix='data-for-gcs',
    bucket='example-s3-bucket-transfer-operators',
    dest_gcs='gs://us-central1-example-environ-361f4221-bucket/data/from-s3/')
```

## Options / Props

### Preconfigured connections

| Connection | Description |
|------------|-------------|
| `google_cloud_default` | Default connection configured by Managed Airflow |
| `bigquery_default` | Default connection configured by Managed Airflow |
| `google_cloud_datastore_default` | Default connection configured by Managed Airflow |
| `google_cloud_storage_default` | Default connection configured by Managed Airflow |

### Secret Manager naming

| Secret name | Name used in DAGs |
|-------------|-------------------|
| `airflow-connections-example_connection` | `example_connection` |
| `airflow-connections-aws_s3` | `aws_s3` |
| `airflow-connections-aws_default` | `aws_default` (default connection of `S3ToGCSOperator`) |

## Notes

- Source: https://docs.cloud.google.com/composer/docs/composer-3/manage-airflow-connections (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Managed Service for Apache Airflow was formerly named Cloud Composer; this is the Managed Airflow (Gen 3) version of the page.
- When a new environment is created, Managed Airflow generates a unique, permanent fernet key and secures connection extras by default; the `fernet_key` is visible on the Configuration page in the Airflow UI.
- DAGs prioritize connections stored in Secret Manager over connections stored in Airflow.
- Warning (source): Airflow prints connection passwords in the output of `connections get`, for connections stored in Airflow and in Secret Manager.
- The `connections add` example and the JSON and URI examples use placeholder credentials (`login`, `password`); the source recommends Secret Manager instead of keeping credentials in Airflow or in DAGs, and a second `connections add` example with `--conn-uri` is omitted here.
- Connection types come from provider packages; install a PyPI package to add a connection type (for example `apache-airflow-providers-google` is preinstalled). Troubleshooting: make sure Secret Manager is configured in the environment, check that the secret name corresponds to the connection used by Airflow, and check that Airflow reads the connection correctly.
- The `S3ToGCSOperator` task is a fragment of a DAG file; the operator's import is not shown in the source, so it is tagged `text`.
- The source also shows the Airflow UI route. The second `S3ToGCSOperator` block for a connection stored in Airflow is identical to the one shown.

## Related

- [write-dags.md](./write-dags.md)
- [install-python-dependencies.md](./install-python-dependencies.md)
- [manage-dags.md](./manage-dags.md)
