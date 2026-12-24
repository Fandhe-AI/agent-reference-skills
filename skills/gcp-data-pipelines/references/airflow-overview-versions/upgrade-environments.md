---
source: https://docs.cloud.google.com/composer/docs/composer-3/upgrade-environments
---

# Upgrade Managed Airflow (Gen 3) environments

How to upgrade a Managed Airflow (Gen 3) environment to a new Airflow version or build, check for PyPI package and DAG compatibility, check a Gen 2 environment for Gen 3 conflicts, and roll back an upgrade. In Gen 3 you do not manage the Managed Airflow version: infrastructure components are upgraded automatically, and you upgrade the Airflow version and build yourself.

## Signature / Usage

### View suggested upgrades

```bash
gcloud composer environments list-upgrades \
  ENVIRONMENT_NAME \
  --location LOCATION
```

```bash
gcloud composer environments list-upgrades example-environment \
  --location us-central1
```

API (`imageVersions.list`):

```text
// GET https://composer.googleapis.com/v1/projects/example-project/
// locations/us-central1/imageVersions
```

### Check for PyPI package conflicts

```bash
gcloud composer environments check-upgrade \
  ENVIRONMENT_NAME \
  --location LOCATION \
  --airflow-version AIRFLOW_VERSION
```

```bash
gcloud composer environments check-upgrade example-environment \
  --location us-central1 \
  --airflow-version 3.3.1-build.16
```

API (`environments.checkUpgrade`), image version in the `imageVersion` field:

```json
{
  "imageVersion": "IMAGE_VERSION"
}
```

### Check a Gen 2 environment for conflicts with Gen 3

Run on a Managed Airflow (Gen 2) environment with a Gen 3 target:

```bash
gcloud composer environments check-upgrade \
  ENVIRONMENT_NAME \
  --location LOCATION \
  --image-version COMPOSER_3_IMAGE_VERSION
```

```bash
gcloud composer environments check-upgrade example-environment \
  --location us-central1 \
  --image-version composer-3-airflow-2
```

```json
{
  "imageVersion": "COMPOSER_3_IMAGE_VERSION"
}
```

### Upgrade the environment

Pause all DAGs and wait for in-progress tasks to finish before upgrading.

The `3.3.1-build.16` examples on this page are for environments that already run Airflow 3; in-place upgrades from Airflow 2 to Airflow 3 are not yet supported (see Notes).

```bash
gcloud composer environments update \
  ENVIRONMENT_NAME \
  --location LOCATION \
  --airflow-version AIRFLOW_VERSION
```

```bash
gcloud composer environments update \
  example-environment \
  --location us-central1 \
  --airflow-version 3.3.1-build.16
```

API: `environments.patch` with the `config.softwareConfig.imageVersion` update mask.

```text
// PATCH https://composer.googleapis.com/v1/projects/example-project/
// locations/us-central1/environments/example-environment?updateMask=
// config.softwareConfig.imageVersion
```

```json
{
  "config": {
    "softwareConfig": {
      "imageVersion": "composer-3-airflow-3.3.1-build.16"
    }
  }
}
```

### Find the previously used version (for a rollback)

```bash
gcloud composer operations list \
--locations LOCATION \
--filter='metadata.resource ~ "environments/ENVIRONMENT_NAME$" (metadata.operationType=UPDATE OR metadata.operationType=CREATE)'
```

```bash
gcloud composer operations describe OPERATION_UUID \
  --location LOCATION \
  --format="value(response.config.softwareConfig.imageVersion)"
```

### Roll back an upgrade

```bash
gcloud composer environments update \
  ENVIRONMENT_NAME \
  --location LOCATION \
  --airflow-version AIRFLOW_VERSION
```

```bash
gcloud composer environments update \
  example-environment \
  --location us-central1 \
  --airflow-version 3.3.1-build.16
```

API: `environments.patch` with the same `config.softwareConfig.imageVersion` update mask; no version aliases.

```json
{
  "config": {
    "softwareConfig": {
      "imageVersion": "composer-3-airflow-3.3.1-build.16"
    }
  }
}
```

## Options / Props

### Upgrade and rollback limits

| Item | Value |
|------|-------|
| Airflow database size | You can't upgrade if the Airflow database contains more than 20 GB of data; a warning is shown during an upgrade when it is above 20 GB. |
| Rollback window | Start the rollback within 30 days of the upgrade; the environment must be in the `RUNNING` state. |
| Rollback from | Upgrades done from Airflow 3 versions, or from Airflow 2 versions starting with the airflow-2.7.3-build.0 build. |
| Rollback to (target) | airflow-2.11.1-build.20 or later, airflow-3.2.2-build.7 or later, and airflow-3.3.1-build.3 or later. |
| End-of-support targets | Rolling back to a build past its end of support date is possible; skip-version and multiple successive rollbacks are possible if every target satisfies the limits (for example A > B > C > B > A, or A > B > C > A). |
| Version aliases in rollback | Not allowed; use the `x.y.z-build.t` format (gcloud) or `composer-3-airflow-x.y.z-build.t` (API). |
| Regional availability | Releases roll out gradually to all regions over several days; the latest version might not be available in your region yet. |
| Automatic infrastructure upgrade grace period | Airflow workers are gracefully terminated with a grace period of 24 hours. |

### Upgrade check conflict types (Gen 2 environment, Gen 3 target)

| Type | Meaning |
|------|---------|
| `BLOCKING` | Incompatible configuration elements that aren't supported in Gen 3; address before migrating. |
| `NON_BLOCKING` | Elements that differ in Gen 3 and might cause unexpected behavior (for example changed defaults such as the default maintenance window); check before migrating. |
| PyPI package conflicts | Reported separately from configuration conflicts, as in a regular PyPI compatibility check (`containsPypiModulesConflict`). |

### Image version field messages (Console, Environment configuration tab)

| Message | Meaning |
|---------|---------|
| Newest available version | Image is fully supported. |
| New version available | Image is fully supported and you can upgrade it. |
| Support for this image version ends in... | Image approaches the end of the full support period. |
| This version is not supported as of... | Environment is past the full support period. |

### What a rollback preserves

| Item | Behavior |
|------|----------|
| DAG files, execution history, task instance states, XComs | Remain intact in the metadata database. |
| Environment configuration | Airflow configuration overrides, environment variables, custom PyPI packages and scaling settings are preserved; with non-strict PyPI version requirements the package version might differ after rollback; configuration changed during the upgrade is not reverted. |
| Logs and monitoring | Cloud Logging task logs and Cloud Monitoring metrics history are preserved. |
| Airflow database schema | Alembic migrations between the current and target Airflow versions are rolled back. |

## Notes

- Source: https://docs.cloud.google.com/composer/docs/composer-3/upgrade-environments (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Managed Airflow upgrades infrastructure components automatically during maintenance windows; this cannot be disabled in Gen 3, but custom maintenance windows control when it runs. Such upgrades can restart Airflow components; workers are terminated gracefully with a grace period of 24 hours, so use deferrable operators for tasks longer than 24 hours. While an upgrade runs you can't start other environment-level operations (DAGs still run).
- Managed Airflow does not automatically upgrade the Airflow version and build; on a manual upgrade it re-deploys the Airflow components, applies configuration such as custom PyPI packages and Airflow configuration overrides, and updates the `airflow_db` connection to the new Cloud SQL database. The environment bucket URL and Airflow web server URL do not change.
- Caution: when an environment upgrades to a new Airflow version or build, or rolls back, all running tasks are terminated; Airflow then schedules them for a retry depending on the DAG retry configuration. The source recommends creating a snapshot first, knowing the differences between Airflow versions and provider packages, and making sure DAGs are compatible. Try upgrades in a disposable environment first.
- Caution: a rollback "isn't atomic". If a database migration dropped a column during the upgrade, the rollback recreates the column "but does not restore the previous data in that column", which can lose data in the Airflow metadata database. If a rollback fails, Managed Airflow tries to restore the pre-rollback state; review the error and Cloud Logging.
- Large objects transferred with XCom impact Airflow database performance and can cause failures when loading snapshots or upgrading; consider Cloud Storage for large volumes.
- Agentic upgrade check (Google Cloud console only): Managed Airflow Agent reports whether DAG code is compatible, compatible with behavior changes, or requires code changes, based on static code inspection of DAGs, supporting files in `/dags`, `/plugins`, `/data`, custom PyPI packages and Airflow configuration overrides. It is read-only, does not modify the environment, run DAGs or put the environment in an updating state, and relies on your user account permissions. The report also lists imported modules, plugins or custom PyPI packages that could not be read and remain unverified. Test your DAGs to confirm runtime compatibility. The Conversational Analytics API that runs the agent has its own data residency policy; the conversation might be handled in a region different from your environment's location.
- The PyPI conflict check verifies only PyPI package dependencies, not DAG source code, and a successful check does not guarantee a successful upgrade. Use `--async` with `check-upgrade` and read the result with `gcloud composer operations describe`. The checking of Gen 2 environments for Gen 3 compatibility is not possible in the Console, which only checks PyPI package compatibility; an in-place migration from Gen 2 to Gen 3 is not possible.
- Rollback is not supported in Google Cloud console; use gcloud CLI, API, or Terraform. The previous version appears in the second-to-last `UPDATE` (or `CREATE`) operation in the `gcloud composer operations list` output.
- gcloud flags `--airflow-version`, `--image-version`, `--async`, `--location` exist on `gcloud composer environments check-upgrade` and `update` in gcloud 593.0.0; `list-upgrades` takes `--location`; `gcloud composer operations list` takes `--locations`.
- Terraform examples (`google_composer_environment` with `config.software_config.image_version`, provider `google-beta`) are omitted here; see gcp-iac for Terraform.
- Check API / gcloud: checking whether an environment is up to date is not available in gcloud or the API; use list-upgrades instead. The source also shows Console steps and example command output.
- Naming: Managed Service for Apache Airflow was formerly Cloud Composer; the gcloud group stays `composer`.
- Source: https://docs.cloud.google.com/composer/docs/composer-3/upgrade-environments (retrieved 2026-12-24): image version in the examples and the contents of the agentic upgrade check report.
- Airflow 2 to Airflow 3: in-place upgrades of existing Gen 3 environments from Airflow 2 to Airflow 3 are "Not yet supported in Airflow 3" (https://docs.cloud.google.com/composer/docs/composer-versioning-overview, retrieved 2026-12-24). The `3.3.1-build.16` upgrade examples above therefore apply to environments that already run Airflow 3.

### Python 3.12 (Airflow 3.3.1, 3.2.2 and 2.11.1)

- Applies from `composer-3-airflow-3.3.1-build.12`, `composer-3-airflow-3.2.2-build.16`, `composer-3-airflow-2.11.1-build.29` (Gen 3) and `composer-2.19.0-airflow-2.11.1` (Gen 2); earlier builds use Python 3.11.8 (https://docs.cloud.google.com/composer/docs/composer-versions, retrieved 2026-12-24).
- Newly created environments use Python 3.12.16 and Python 3.11.8 is no longer available to them; existing environments keep 3.11.8 until you upgrade to a version that uses 3.12.16.
- Removed modules and APIs include `imp`, `asyncore`, `asynchat`, `smtpd`, `configparser.SafeConfigParser` and `unittest` aliases such as `assertEquals`. The `backports.tarfile` module is no longer preinstalled.
- `PythonVirtualenvOperator`: Python 3.12 virtual environments don't include `setuptools`, and `setuptools` 82 and later doesn't provide `pkg_resources`. If virtualenv tasks use packages that need `pkg_resources`, add `setuptools<82` to the operator's `requirements`.
- Old package versions without Python 3.12 support fail to install: change the version constraint to a version that supports 3.12, or remove it. To run code that requires Python 3.11, use `KubernetesPodOperator`.
- Invalid escape sequences such as `'\['` now produce a `SyntaxWarning`; use raw strings.
- Before upgrading, run the agentic upgrade check and the PyPI package conflict check. If custom PyPI packages fail to install, the upgrade fails and the environment stays on the previous version and packages.
- If the environment becomes unhealthy or DAGs fail after the upgrade: in Gen 3, roll back to a previous build that uses Python 3.11.8; in Gen 2, create an environment with a previous version that uses 3.11.8 and load a snapshot taken before the upgrade.
- Source: https://docs.cloud.google.com/composer/docs/release-notes (release note December 2, 2026; retrieved 2026-12-24)

### Removed `ray_dist.jar` (Airflow 3.3.1, 3.2.2 and 2.11.1)

- Images and builds no longer preinstall `site-packages/ray/jars/ray_dist.jar`, the Java runtime that Ray uses for Java and cross-language (Python-Java) workloads. Existing environments are affected when upgraded to a version or build without it.
- Python-only Ray workloads are unaffected, as are remote Java or cross-language Ray jobs submitted to an external cluster (which use the JAR in the cluster image).
- Action might be required only if a local Java or cross-language Ray runtime starts directly inside an Airflow worker, or custom code reads that JAR path. To supply the library for such a local runtime: (1) extract `ray_dist.jar` from the exact version of the `ray` package installed in your environment; (2) upload it to the `data/` folder of the environment's bucket; (3) add the JAR path to your Ray jobs with Ray's `java_jars` runtime environment option.
- Source: https://docs.cloud.google.com/composer/docs/release-notes (release note December 2, 2026; retrieved 2026-12-24)

## Related

- [composer-versioning-overview.md](./composer-versioning-overview.md)
- [update-environments.md](./update-environments.md)
- [environment-scaling.md](./environment-scaling.md)
