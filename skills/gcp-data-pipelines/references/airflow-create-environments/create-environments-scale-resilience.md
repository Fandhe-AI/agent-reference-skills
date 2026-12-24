---
source: https://docs.cloud.google.com/composer/docs/composer-3/create-environments
---

# Create Managed Airflow (Gen 3) environments: scale, resilience and database zone

Optional Steps 4 to 6 of creating a Managed Airflow (Gen 3) environment: environment size and workloads configuration (scheduler, triggerer, DAG processor, web server, workers), high resilience mode, and the preferred Cloud SQL zone of the Airflow database. All scale and performance parameters can be changed after the environment is created. The basic creation steps are in [create-environments.md](./create-environments.md).

## Signature / Usage

### Step 4. Scale and performance (optional)

If you omit an argument, Managed Airflow uses the default value.

```bash
gcloud composer environments create ENVIRONMENT_NAME \
    --location LOCATION \
    --image-version composer-3-airflow-3.3.1-build.16 \
    --service-account "SERVICE_ACCOUNT" \
    --environment-size ENVIRONMENT_SIZE \
    --scheduler-count SCHEDULER_COUNT \
    --scheduler-cpu SCHEDULER_CPU \
    --scheduler-memory SCHEDULER_MEMORY \
    --scheduler-storage SCHEDULER_STORAGE \
    --triggerer-count TRIGGERER_COUNT \
    --triggerer-cpu TRIGGERER_CPU \
    --triggerer-memory TRIGGERER_MEMORY \
    --dag-processor-count DAG_PROCESSOR_COUNT \
    --dag-processor-cpu DAG_PROCESSOR_CPU \
    --dag-processor-memory DAG_PROCESSOR_MEMORY \
    --dag-processor-storage DAG_PROCESSOR_STORAGE \
    --web-server-cpu WEB_SERVER_CPU \
    --web-server-memory WEB_SERVER_MEMORY \
    --web-server-storage WEB_SERVER_STORAGE \
    --worker-cpu WORKER_CPU \
    --worker-memory WORKER_MEMORY \
    --worker-storage WORKER_STORAGE \
    --min-workers WORKERS_MIN \
    --max-workers WORKERS_MAX
```

REST: in `Environment` > `EnvironmentConfig` > `WorkloadsConfig`, plus `config.environmentSize`. The source's example request. The body is a partial example: merge its fields into the Step 2 request body in [create-environments.md](./create-environments.md), which also sets `config.softwareConfig.imageVersion` (an image version is required for Managed Airflow (Gen 3); by default, the API uses the default image for Managed Airflow (Gen 2)).

```text
// POST https://composer.googleapis.com/v1/{parent=projects/*/locations/*}/environments
```

Adapted (not in the official docs): the `serviceAccount` value is joined onto one line (the source splits the JSON string across three lines, which is not valid JSON).

```json
{
  "name": "projects/example-project/locations/us-central1/environments/example-environment",
  "config": {
    "workloadsConfig": {
      "scheduler": {
        "cpu": 2.5,
        "memoryGb": 2.5,
        "storageGb": 2,
        "count": 1
      },
      "triggerer": {
        "cpu": 0.5,
        "memoryGb": 0.5,
        "count": 1
      },
      "dagProcessor": {
        "count": 1,
        "cpu": 0.5,
        "memoryGb": 2,
        "storageGb": 1
      },
      "webServer": {
        "cpu": 1,
        "memoryGb": 2.5,
        "storageGb": 2
      },
      "worker": {
        "cpu": 1,
        "memoryGb": 2,
        "storageGb": 2,
        "minCount": 2,
        "maxCount": 4
      }
    },
    "environmentSize": "ENVIRONMENT_SIZE_SMALL",
    "nodeConfig": {
      "serviceAccount": "example-account@example-project.iam.gserviceaccount.com"
    }
  }
}
```

### Step 5. High resilience mode (optional)

Set `--enable-high-resilience`, `--enable-private-environment` (and other networking parameters) for a Private IP environment if required, `--scheduler-count` to `2`, `--triggerer-count` to `0` or a value between `2` and `10` (with `--triggerer-cpu` and `--triggerer-memory` when you use triggerers), and `--min-workers` to `2` or more.

Adapted (not in the official docs): `--triggerer-memory 0.5` is written `0.5GB` (gcloud 593.0.0 rejects the unit-less `0.5`; the source's own scale example uses `--triggerer-memory 0.5GB`).

```bash
gcloud composer environments create ENVIRONMENT_NAME \
    --location LOCATION \
    --image-version composer-3-airflow-3.3.1-build.16 \
    --service-account "SERVICE_ACCOUNT" \
    --enable-high-resilience \
    --enable-private-environment \
    --scheduler-count 2 \
    --triggerer-count 2 \
    --triggerer-cpu 0.5 \
    --triggerer-memory 0.5GB \
    --min-workers 2
```

REST: in `Environment` > `EnvironmentConfig`, enable the high resilience mode (the source's template body). The body is a partial example: merge its fields into the Step 2 request body in [create-environments.md](./create-environments.md), which also sets `config.softwareConfig.imageVersion` (an image version is required for Managed Airflow (Gen 3); by default, the API uses the default image for Managed Airflow (Gen 2)).

Adapted (not in the official docs): the field is written `resilienceMode` (the name in the `composer` v1 Discovery document); the source shows `resilience_mode`.

```json
{
  "name": "projects/PROJECT_ID/locations/LOCATION/environments/ENVIRONMENT_NAME",
  "config": {
    "resilienceMode": "HIGH_RESILIENCE",
    "nodeConfig": {
      "serviceAccount": "SERVICE_ACCOUNT"
    }

  }
}
```

### Step 6. Cloud SQL zone (optional, standard resilience only)

```bash
gcloud composer environments create ENVIRONMENT_NAME \
    --location LOCATION \
    --image-version composer-3-airflow-3.3.1-build.16 \
    --service-account "SERVICE_ACCOUNT" \
    --cloud-sql-preferred-zone SQL_ZONE
```

REST: in `Environment` > `DatabaseConfig` (the source's template body). The body is a partial example: merge its fields into the Step 2 request body in [create-environments.md](./create-environments.md), which also sets `config.softwareConfig.imageVersion` (an image version is required for Managed Airflow (Gen 3); by default, the API uses the default image for Managed Airflow (Gen 2)).

```json
{
  "name": "projects/PROJECT_ID/locations/LOCATION/environments/ENVIRONMENT_NAME",
  "config": {
    "databaseConfig": {
      "zone": "SQL_ZONE"
    },
      "nodeConfig": {
      "serviceAccount": "SERVICE_ACCOUNT"
    }
  }
}
```

`SQL_ZONE` is the preferred Cloud SQL zone; it must be located in the region where the environment is located.

## Options / Props

### Scale and performance (gcloud flags)

| Flag | Description |
|------|-------------|
| `--environment-size` | `small`, `medium`, `large`, `extra-large` (REST: `ENVIRONMENT_SIZE_SMALL`, `ENVIRONMENT_SIZE_MEDIUM`, `ENVIRONMENT_SIZE_LARGE`, `ENVIRONMENT_SIZE_EXTRA_LARGE`) |
| `--scheduler-count`, `--scheduler-cpu`, `--scheduler-memory`, `--scheduler-storage` | Number of schedulers; CPU (vCPU), memory and disk of a scheduler |
| `--triggerer-count` | Default `0`. Standard resilience: `0` to `10`. High resilience: `0` or `2` to `10` |
| `--triggerer-cpu` | vCPU units. Allowed values: `0.5`, `0.75`, `1`. Default `0.5` |
| `--triggerer-memory` | GB. Default `0.5`. Minimum equals the triggerer CPU count; maximum equals the triggerer CPU count multiplied by 6.5 (CPU `1`: minimum `1`, maximum `6.5`) |
| `--dag-processor-count`, `--dag-processor-cpu`, `--dag-processor-memory`, `--dag-processor-storage` | Number of DAG processors; CPU, memory and disk of the DAG processor. Highly resilient environments require at least two DAG processors |
| `--web-server-cpu`, `--web-server-memory`, `--web-server-storage` | CPU, memory and disk of the Airflow web server |
| `--worker-cpu`, `--worker-memory`, `--worker-storage` | CPU, memory and disk of an Airflow worker |
| `--min-workers`, `--max-workers` | Minimum and maximum number of Airflow workers |

Memory and disk values are a whole number followed by `KB`, `MB` or `GB` (default unit `GB`), for example `10GB`.

### REST fields (`WorkloadsConfig`)

| Component | Fields |
|-----------|--------|
| `scheduler` | `cpu`, `memoryGb`, `storageGb`, `count` |
| `triggerer` | `count`, `cpu`, `memoryGb` |
| `dagProcessor` | `count`, `cpu`, `memoryGb`, `storageGb` |
| `webServer` | `cpu`, `memoryGb`, `storageGb` |
| `worker` | `cpu`, `memoryGb`, `storageGb`, `minCount`, `maxCount` |

### High resilience

| Item | Value |
|------|-------|
| Availability | Gen 3: starting from Airflow builds composer-3-airflow-2.10.2-build.13 and composer-3-airflow-2.9.3-build.20 |
| Schedulers | Exactly two, in separate zones |
| Triggerers | At least two (if the number of triggerers isn't `0`) |
| DAG processors | At least two |
| Web servers | Two |
| Workers | Minimum number of workers is two |
| Cloud SQL | Primary instance and standby instance in different zones |

## Notes

- Source: https://docs.cloud.google.com/composer/docs/composer-3/create-environments (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Managed Airflow was formerly Cloud Composer; Managed Airflow (Gen 3) was Cloud Composer 3. This page is for Gen 3.
- The Step 4, 5 and 6 REST bodies are the source's per-step example and templates, which show only the fields of that step; the same source page says "You must specify an image version for Managed Airflow (Gen 3). By default, Cloud Composer API uses the default image for Managed Airflow (Gen 2)." They are kept verbatim (apart from the Adapted fixes) and marked as partial bodies to merge into the Step 2 body in [create-environments.md](./create-environments.md).
- Scale: more schedulers do not always improve performance; the source recommends starting with two schedulers and monitoring. Resource limits must exceed the minimum requirements because sidecar containers use part of the allocation. Triggerers are needed for deferrable operators (at least one, or two in highly resilient environments); DAG processors run as a separate component in Gen 3. Workers change dynamically between the minimum and maximum depending on the number of tasks in the queue.
- Source inconsistency: the source says "In Managed Airflow (Gen 3), the Airflow triggerer is enabled by default" and also "The default value for this flag is `0`" for `--triggerer-count`.
- Production: the source strongly recommends highly resilient environments for production use cases. In high resilience mode you can't pick the database zone; Managed Airflow selects two zones in the region. Enabling high resilience on an existing environment with a preferred Cloud SQL zone removes that setting.
- Source inconsistency: the gcloud 593.0.0 help describes `--cloud-sql-preferred-zone` and `--enable-high-resilience` as "supported for Composer 2 Environments", while this page documents both for Gen 3.
- Terraform: "An update to the resilience mode field causes a failure instead of leading to recreating the Managed Airflow environment." Terraform is covered by the gcp-iac skill.
- Corrected from the official docs: the scale example wrote the service account as `"serviceAccount": "` / `example-account@example-project.iam.gserviceaccount.com` / `"` on three lines; a JSON string can't contain a line break.
- Corrected from the official docs: the high resilience gcloud example had `--triggerer-memory 0.5`; gcloud 593.0.0 rejects it ("given value must be of the form DECIMAL[UNITS] ... received: 0.5"). The help for `--triggerer-memory` gives "ex. 512MB, 3GB, 2. If units are not provided, defaults to GB."
- Source inconsistency: the source's note says "The specified value for memory and disk space must be a whole number followed by a size unit of `KB` for kilobyte, `MB` for megabyte, or `GB` for gigabyte", while its own scale example uses `--triggerer-memory 0.5GB`. gcloud 593.0.0 accepts `0.5GB` (parse check of the Step 5 command).
- Corrected from the official docs: the high resilience REST body used `"resilience_mode": "HIGH_RESILIENCE"`; the Discovery field is `resilienceMode`.
- `ENVIRONMENT_SIZE` and the other upper-case values in the Step 4 gcloud template are placeholders; gcloud rejects them until replaced (for example `--environment-size` accepts only the listed sizes).
- Omitted: the Console and Terraform forms, the Step 4 REST template body (its numeric placeholders are unquoted, which is not valid JSON; the filled example is shown instead), the filled-in Step 4 and Step 6 gcloud examples and the Step 5 and Step 6 REST examples (they put the service account value across several lines inside quotes).
- Source: https://docs.cloud.google.com/composer/docs/composer-3/create-environments (retrieved 2026-12-24): image version in the create commands.

## Related

- [create-environments.md](./create-environments.md)
- [create-environments-networking-config.md](./create-environments-networking-config.md)
- gcloud: https://docs.cloud.google.com/sdk/gcloud/reference/composer/environments/create
- REST: https://docs.cloud.google.com/composer/docs/reference/rest/v1/projects.locations.environments
