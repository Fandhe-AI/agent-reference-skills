---
source: https://docs.cloud.google.com/composer/docs/composer-3/delete-environments
---

# Delete Managed Airflow (Gen 3) environments

How to delete a Managed Airflow (Gen 3) environment with the Console, gcloud, the API or Terraform. Deleting an environment does not delete its Cloud Storage bucket or its Cloud Logging logs; delete them separately if they are no longer needed.

## Signature / Usage

### Delete the environment (gcloud)

```bash
gcloud composer environments delete ENVIRONMENT_NAME \
    --location LOCATION
```

### Delete the environment's bucket (gcloud)

Deleting the bucket deletes all objects in it, such as DAGs and plugins. Recovery may not be possible, depending on the bucket's soft delete settings and the time since deletion.

```bash
gcloud storage rm gs://BUCKET_NAME --recursive
```

### API

Construct an [`environments.delete`](https://docs.cloud.google.com/composer/docs/reference/rest/v1/projects.locations.environments/delete) request with the environment ID. The source shows no request body.

## Options / Props

| Name | Description |
|------|-------------|
| `ENVIRONMENT_NAME` | Name of the environment |
| `LOCATION` | Region where the environment is located |
| `BUCKET_NAME` | Name of the environment's bucket, for example `us-central1-example-environ-c1616fe8-bucket` |

### Resources not deleted automatically

| Resource | Action |
|----------|--------|
| The environment's Cloud Storage bucket | Export data and delete it manually if no longer needed |
| Cloud Logging logs | Delete as needed |
| Alerting policies on environment metrics | Delete these policies before deleting the environment |

## Notes

- Source: https://docs.cloud.google.com/composer/docs/composer-3/delete-environments (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Managed Airflow was formerly Cloud Composer; this page is for Managed Airflow (Gen 3). Gen 2 and Legacy Gen 1 have separate pages.
- Destructive: `gcloud composer environments delete` removes the environment, and the source warns that after the bucket is deleted its objects (DAGs, plugins) might not be recoverable, depending on the bucket's soft delete settings and the time since deletion. Try it in a disposable project first.
- To avoid charges, export your data and delete the bucket and the logs as needed. Alternatively, reuse the bucket as a custom bucket for a new environment (for example to preserve policies or CI/CD integrations): https://docs.cloud.google.com/composer/docs/composer-3/custom-bucket
- Terraform: to delete an environment, remove the Managed Airflow configuration from the resource configuration and run `terraform apply`. The bucket is not deleted automatically. Terraform is covered by the gcp-iac skill.
- `gcloud storage rm` belongs to the `storage` group (gcp-storage skill) and was not checked against the gcloud help available for this skill.
- Omitted: the Console steps.

## Related

- [create-environments.md](./create-environments.md)
- gcloud: https://docs.cloud.google.com/sdk/gcloud/reference/composer/environments/delete
