---
source: https://docs.cloud.google.com/composer/docs/composer-3/create-environments
---

# Create Managed Airflow (Gen 3) environments

How to create a Managed Airflow (Gen 3) environment: choose the environment's service account, create it with default parameters, and optionally enable development mode. The other optional steps of the same source page are split into [create-environments-scale-resilience.md](./create-environments-scale-resilience.md) (scale and performance, high resilience, Cloud SQL zone) and [create-environments-networking-config.md](./create-environments-networking-config.md) (networking, network tags, web server access, Airflow overrides and environment variables, maintenance windows, data lineage, CMEK, custom bucket, database retention, labels). The approximate time to create an environment is 25 minutes. The gcloud group is `composer` and the REST host is `composer.googleapis.com`.

## Signature / Usage

### Step 1. Environment's service account

- You can't change the environment's service account later.
- Required role: **Composer Worker** (`composer.worker`; role ID `roles/composer.worker`). Add extra permissions only when DAGs need them.
- Several environments can share one service account; extra permissions granted to it apply to all of them.

### Step 2. Basic setup

An image version is required for Managed Airflow (Gen 3). Name rules, `LOCATION` and `SERVICE_ACCOUNT` are described under Options / Props.

```bash
gcloud composer environments create ENVIRONMENT_NAME \
    --location LOCATION \
    --image-version IMAGE_VERSION \
    --service-account "SERVICE_ACCOUNT"
```

REST: construct an [`environments.create`](https://docs.cloud.google.com/composer/docs/reference/rest/v1/projects.locations.environments/create) request (`POST https://composer.googleapis.com/v1/{parent=projects/*/locations/*}/environments`, the request line of the source's example). Request body (the source's template):

```json
{
  "name": "projects/PROJECT_ID/locations/LOCATION/environments/ENVIRONMENT_NAME",
  "config": {
    "softwareConfig": {
      "imageVersion": "IMAGE_VERSION"
    },
    "nodeConfig": {
      "serviceAccount": "SERVICE_ACCOUNT"
    }
  }
}
```

### Step 3. Development mode (optional)

gcloud (`beta` track; `--enable-development-mode` is not in the GA `create` help):

```bash
gcloud beta composer environments create ENVIRONMENT_NAME \
    --location LOCATION \
    --image-version composer-3-airflow-3 \
    --service-account "SERVICE_ACCOUNT" \
    --enable-development-mode
```

REST: in the `Environment` resource, set the `mode` field to `DEVELOPMENT`. The source's example sends the request to the `v1beta1` API:

```text
// POST https://composer.googleapis.com/v1beta1/{parent=projects/*/locations/*}/environments
```

Adapted (not in the official docs): the request body adds the image version and the environment's service account of Step 2 (`config.softwareConfig.imageVersion`, `config.nodeConfig.serviceAccount`) to the source's template, which sends only `name` and `mode` (see Notes).

```json
{
  "name": "projects/PROJECT_ID/locations/LOCATION/environments/ENVIRONMENT_NAME",
  "mode": "DEVELOPMENT",
  "config": {
    "softwareConfig": {
      "imageVersion": "IMAGE_VERSION"
    },
    "nodeConfig": {
      "serviceAccount": "SERVICE_ACCOUNT"
    }
  }
}
```

## Options / Props

### Basic parameters

| Name | Description |
|------|-------------|
| `ENVIRONMENT_NAME` | Must start with a lowercase letter followed by up to 62 lowercase letters, numbers, or hyphens, and can't end with a hyphen. It is used to create subcomponents, so it must also be valid as a Cloud Storage bucket name. |
| `LOCATION` | The region where the environment is located. |
| `IMAGE_VERSION` | Name of a Managed Airflow image, for example `composer-3-airflow-3.3.1-build.16`. |
| `SERVICE_ACCOUNT` | The environment's service account (can't be changed later). |

### Development mode constraints

| Constraint | Value |
|------------|-------|
| Supported environments | Only Managed Airflow (Gen 3) environments with Airflow 3, Airflow 2.11.1 and Airflow 2.10.5 |
| Resilience | Only standard resilience mode |
| Size and resources | Small environment size and default resource limits of the Small environment preset; the number of Airflow components and resource limits can't be changed |

## Notes
- Corrected from the official docs: the development mode request bodies in the source send only `"name"` and `"mode": "DEVELOPMENT"` (the example also with a mis-indented `"mode"` line), while the same page says that an image version is required for Managed Airflow (Gen 3) and that the environment's service account can't be changed later. The body here adds `config.softwareConfig.imageVersion` and `config.nodeConfig.serviceAccount` from the Step 2 template; `mode`, `softwareConfig.imageVersion` and `nodeConfig.serviceAccount` are fields of `Environment` / `EnvironmentConfig` in the `composer` `v1` and `v1beta1` Discovery documents.

- Source: https://docs.cloud.google.com/composer/docs/composer-3/create-environments (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Managed Airflow was formerly Cloud Composer; Managed Airflow (Gen 3) was Cloud Composer 3. This page is for Gen 3. Gen 2 and Legacy Gen 1 have separate pages. "On **September 15, 2026** , all Managed Airflow (Legacy Gen 1) environments will reach their planned end of life, and you won't be able to use them." (https://docs.cloud.google.com/composer/docs/composer-versioning-overview, retrieved 2026-11-28)
- You must specify an image version for Managed Airflow (Gen 3). By default, the API uses the default image for Managed Airflow (Gen 2); the source says a change that switches the default from Gen 2 to Gen 3 is being rolled out gradually.
- Enable the Cloud Composer API first. A Terraform service account needs a role with the `composer.environments.create` permission.
- VPC Service Controls: to deploy inside a security perimeter see https://docs.cloud.google.com/composer/docs/composer-3/configure-vpc-sc; there are known limitations (https://docs.cloud.google.com/vpc-service-controls/docs/supported-products#composer).
- Production: the source highly recommends highly resilient environments. The Airflow database is zonal; in a zonal outage, Airflow tasks executed in the affected zone are interrupted and marked as failed. See [create-environments-scale-resilience.md](./create-environments-scale-resilience.md).
- Permissive: the environment's service account can have too broad permissions on the project. Users who can add or modify DAGs in the environment's bucket (including a custom bucket) can run code as the service account and exercise all its permissions.
- Development mode environments must not be used in production; they can be hibernated. Terraform support for development mode isn't available yet.
- `--enable-development-mode` appears only in the `beta` `create` help in gcloud 593.0.0; the GA `create` help has no such flag.
- Omitted: the Console and Terraform forms, the filled-in gcloud and REST examples of the basic setup (they put the service account value across several lines inside quotes), and the development mode REST template body (the source's example body, which carries the request line, is shown instead).
- Source: https://docs.cloud.google.com/composer/docs/composer-3/create-environments (retrieved 2026-12-24): image version example.

## Related

- [create-environments-scale-resilience.md](./create-environments-scale-resilience.md)
- [create-environments-networking-config.md](./create-environments-networking-config.md)
- [delete-environments.md](./delete-environments.md)
- gcloud: https://docs.cloud.google.com/sdk/gcloud/reference/composer/environments/create
- REST: https://docs.cloud.google.com/composer/docs/reference/rest/v1/projects.locations.environments
