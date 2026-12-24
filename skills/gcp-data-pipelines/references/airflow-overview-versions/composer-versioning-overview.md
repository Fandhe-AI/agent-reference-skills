---
source: https://docs.cloud.google.com/composer/docs/composer-versioning-overview
---

# Managed Airflow versioning overview

Describes the major versions of Managed Service for Apache Airflow (Managed Airflow Gen 3, Gen 2, Legacy Gen 1), their differences, Airflow 3 support, image version schemas and aliases, and the support and deprecation policy per generation.

## Signature / Usage

### Create an environment with a full image version

```bash
gcloud composer environments create example-environment \
    --location us-central1 \
    --image-version composer-3-airflow-3.3.1-build.16 \
    --service-account ENVIRONMENT_SERVICE_ACCOUNT
```

## Options / Props

### Major versions

| Version | Description |
|---------|-------------|
| Managed Airflow (Gen 3) | Simplified network setup; hides infrastructure components including the environment's cluster and the environment's dependencies on other services. |
| Managed Airflow (Gen 2) | The environment's cluster scales automatically to meet resource demands. |
| Managed Airflow (Legacy Gen 1) | Manual environment scaling; the infrastructure is deployed to your projects and networks. |

### Comparison of Managed Airflow versions

| Feature | Legacy Gen 1 | Gen 2 | Gen 3 |
|---|---|---|---|
| Image version | `composer-1.b.c-airflow-x.y.z` | `composer-2.b.c-airflow-x.y.z` | `composer-3-airflow-x.y.z-build.t` |
| Airflow versions | Airflow `1.10.*` and Airflow 2 | Airflow 2 | Airflow 2, Airflow 3 |
| Python versions | 3.8.12 | 3.11.8 (3.11.5 and 3.8.12 in earlier versions) | 3.11.8 |
| Environment's cluster | Standard mode VPC-native or Routes-based GKE cluster | Autopilot mode VPC-native GKE cluster | Environment's cluster is not deployed into your project. |
| Horizontal scaling | Can adjust the number of nodes in the environment's cluster (changes the number of Airflow workers). Can adjust the number of Airflow schedulers. | Automatically scaling number of Airflow workers, based on demand. Can set and change upper and lower limits for the number of workers. Can adjust the number of Airflow schedulers and triggerers. | Automatically scaling number of Airflow workers, based on demand. Can set and change upper and lower limits for the number of workers. Can adjust the number of Airflow schedulers, triggerers, and DAG processors. |
| Vertical scaling | Can set machine types for cluster nodes, Airflow web server and database when creating an environment. Can change machine types for Airflow web server and database. | Can set and change the workloads configuration: CPU, memory, and storage parameters for Airflow workers, schedulers, web server, and the environment size. | Can set and change the workloads configuration: CPU, memory, and storage parameters for Airflow workers, schedulers, web server, DAG processors, and the environment size. |
| Pricing model | Managed Airflow (Legacy Gen 1) pricing model | Managed Airflow (Gen 2) pricing model | Managed Airflow (Gen 3) pricing model |
| Access control | Managed Airflow (Legacy Gen 1) roles | Managed Airflow roles. Uses Workload Identity Federation for GKE and requires additional permissions for the Managed Airflow Service Agent account. | Managed Airflow roles. Uses Workload Identity Federation for GKE. Extra permissions are not required |
| Access through Workforce Identity Federation | Not supported | Supported | Supported |
| Highly Resilient environments | Not supported | Supported | Supported |
| Database retention policy | Not supported | Not yet available | Supported |
| Private IP networking | VPC peerings | Private Service Connect | Simplified network setup. Can be changed between Public and Private IP in an existing environment. |
| VPC Service Controls | Supported | Supported | Supported |
| Airflow executors | Celery Executor | Celery Executor | CeleryKubernetes Executor |
| Airflow triggerer (deferrable operators) | Not supported | Supported | Supported |
| Custom service account for KubernetesPodOperator | Supported | Supported | Not supported |
| CMEK | Supported | Supported | Supported |
| Web server access controls | Supported | Supported | Supported |
| Restarting web server | Supported | Supported | Supported |
| Web server plugins | Supported in Airflow 1 environments with disabled DAG serialization. | Supported | Supported, plugins can be disabled and enabled on demand. |
| Scheduler plugins | Not supported | Supported | Not supported |
| Listeners | Not supported | Supported | Only task-level listeners |
| TimeTables | Only Built-In | Custom and Built-In | Only Built-In |
| Scheduler custom PyPI packages | Not supported | Supported | Not supported |
| Installing custom plugins | Supported | Supported | Supported |
| Maintenance operations | All tasks can be impacted. | Tasks that take less than 55 minutes to execute are not impacted. | Tasks that take less than 24 hours to execute are not impacted. |
| Storing Snapshots | Supported for Airflow 2.x and 1.10.15 versions | Supported | Supported |
| Loading Snapshots | Not supported | Supported | Supported |
| Scheduled Snapshots | Not supported | Supported | Supported |
| Custom environment's bucket | Not supported | Supported | Supported |
| Saving Airflow task logs only in Cloud Logging | Not supported | Supported | Supported |
| Data lineage integration | Not supported | Supported | Supported |
| Composer Local Development CLI tool | Not supported | Supported | Supported |

### Gen 3 features not yet supported in Airflow 3

| Feature | Status | Description |
|---|---|---|
| Upgrades to Airflow 3 (snapshots) | Not yet supported in Airflow 3 | Side-by-side migration of existing Managed Airflow (Gen 3) environments from Airflow 2 to Airflow 3 using snapshots. |
| Upgrades to Airflow 3 (in-place) | Not yet supported in Airflow 3 | In-place upgrades of existing Managed Airflow (Gen 3) environments from Airflow 2 to Airflow 3 by specifying a version with Airflow 3 during an upgrade. |

### Airflow 3 feature support

| Feature | Status |
|---|---|
| Airflow 3.0 UI | Supported |
| DAG versioning | Supported |
| Backfills (from Airflow UI) | Supported |
| Event-driven scheduling | Supported |
| Assets | Supported |
| Inference execution and hyper-parameter tuning | Supported |
| airflowctl command-line tool | Supported |
| DAG bundles (other than LocalDagBundle) | Not yet supported in Airflow 3 |
| Edge Executor and tasks in other programming languages | Not yet supported in Airflow 3 |

### Support periods

| Generation | 0-12 months from the release date | 12+ months from the release date |
|---|---|---|
| Gen 3 (per Airflow build) | Environments running this Airflow build are supported. | Unsupported; environments are entirely user-managed. |
| Gen 2 (per Managed Airflow version) | Supported. | Unsupported. |
| Legacy Gen 1 | Same version deprecation policy as Gen 2; new versions were released until the end of March 2023. | Same as Gen 2. |

### Version aliases: Gen 3

| Alias | Airflow version |
|---|---|
| `composer-3-airflow-2` | Latest version and build of Airflow 2 |
| `composer-3-airflow-x.y` | Latest version and build of Airflow within `x.y` major and minor versions |
| `composer-3-airflow-x.y.z` | Latest build of the specified version of Airflow |

### Version aliases: Gen 2

| Alias | Managed Airflow version | Airflow version |
|---|---|---|
| `composer-2-airflow-2` | Latest version of Managed Airflow (Gen 2) | Latest version of Airflow 2 |
| `composer-2-airflow-x.y` | Latest version of Managed Airflow (Gen 2) | Latest version of Airflow within `x.y` major and minor versions |
| `composer-2-airflow-x.y.z` | Latest version of Managed Airflow (Gen 2) | Specified version of Airflow |
| `composer-2.b.c-airflow-x.y` | Specified version of Managed Airflow (Gen 2) | Latest version of Airflow available within `x.y` major and minor versions |

### Version aliases: Legacy Gen 1

| Alias | Managed Airflow version | Airflow version |
|---|---|---|
| `composer-1-airflow-2` | Latest version of Managed Airflow (Legacy Gen 1) | Latest version of Airflow 2 |
| `composer-1-airflow-1` | Latest version of Managed Airflow (Legacy Gen 1) | Latest version of Airflow 1 |
| `composer-1-airflow-x.y` | Latest version of Managed Airflow (Legacy Gen 1) | Latest version of Airflow within `x.y` major and minor versions |
| `composer-1-airflow-x.y.z` | Latest version of Managed Airflow (Legacy Gen 1) | Specified version of Airflow |
| `composer-1.b.c-airflow-x.y` | Specified version of Managed Airflow (Legacy Gen 1) | Latest version of Airflow available within `x.y` major and minor versions. |

### Older aliases that point to Gen 3

| Alias | Equal to |
|---|---|
| `composer-latest-airflow-x.y` | `composer-3-airflow-x.y` |
| `composer-latest-airflow-x.y.z` | `composer-3-airflow-x.y.z` |

### Version arguments in Google Cloud CLI

| Generation | `--image-version` | `--airflow-version` |
|---|---|---|
| Gen 3 | Airflow version and build in the `composer-3-airflow-x.y.z-build.t` format; version aliases are resolved by Google Cloud CLI into the full format. | `x.y.z` = latest build of that Airflow version (alias `composer-3-airflow-x.y.z`); `x.y` = latest build within `x.y` (alias `composer-3-airflow-x.y`); `x.y.z-build.t` = the specified version and build (`composer-3-airflow-x.y.z-build.t`). |
| Gen 2 | `composer-a.b.c-airflow-x.y.z` creates an environment with the specified versions; version aliases first resolve to that format. | `x.y.z` = latest Gen 2 version with the specified Airflow version (alias `composer-2-airflow-x.y.z`); `x.y` = latest Gen 2 version and latest Airflow within `x.y` (alias `composer-2-airflow-x.y`). |
| Legacy Gen 1 | `composer-a.b.c-airflow-x.y.z` creates an environment with the specified versions; version aliases first resolve to that format. | `x.y.z` = alias `composer-1-airflow-x.y.z`; `x.y` = alias `composer-1-airflow-x.y`. |

## Notes

- Source: https://docs.cloud.google.com/composer/docs/composer-versioning-overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/composer/docs/composer-3/run-apache-airflow-dag-gcloud (the source page has no code block). The gcloud flags `--image-version`, `--airflow-version`, `--location`, `--service-account` exist on `gcloud composer environments create` in gcloud 593.0.0.
- Deprecated: "On **September 15, 2026** , all Managed Airflow (Legacy Gen 1) environments will reach their planned end of life, and you won't be able to use them." (https://docs.cloud.google.com/composer/docs/composer-versioning-overview, retrieved 2026-11-28). On March 25, 2024 Legacy Gen 1 entered post-maintenance mode: "Google will not release any further updates to Managed Airflow (Legacy Gen 1), including new versions of Airflow, bugfixes, and security updates." The source recommends migration to Managed Airflow (Gen 3).
- Deprecated: "On **September 15, 2026** , versions 2.0.x of Managed Airflow (Gen 2) will reach their planned end of life, and you won't be able to use them. Versions 2.1.x and later aren't affected by this change." The source recommends upgrading to the latest Gen 2 version or migrating to Gen 3. The source still words both dates in the future tense although it was retrieved on 2026-11-28, after those dates, and still did when re-checked on 2026-12-24.
- Deprecated (Gen 3 support dates): builds that previously had "To be announced" as end-of-support date "are supported until July 1, 2026". Builds released before July 1, 2025 can be supported longer than 12 months; all builds released after July 1, 2025 use the regular 12-month period; builds with a shorter support date are now supported for 12 months since initial release.
- Deprecated (Gen 2 Airflow versions): supporting two minor versions of Airflow 2 per release "is deprecated. Starting in **September, 2026** , we will **release only new builds of Airflow 2.11** in Managed Airflow (Gen 2)." (release note July 24, 2026).
- Gen 2 versioning rules: each release supports two minor versions of Airflow 2 (for example Managed Airflow 2.4.0 supports Airflow 2.4.\* and 2.5.\*); one patch version per minor version (for example 2.4.3); when a new patch appears two patch versions coexist until the previous one is removed in a later release (for example Managed Airflow 2.3.4 supports Airflow 2.5.1 and 2.5.3); patch versions can be skipped (for example Airflow 2.1.3 is skipped and 2.1.4 is available); a release can include updates backported from a later Airflow version.
- Legacy Gen 1: the latest supported Airflow is 2.4.3; only Legacy Gen 1 supports Airflow 1.10.15, the latest Airflow 1 release.
- Gen 3 image schema `composer-3-airflow-x.y.z-build.t`: the build number is defined by Managed Airflow, not by the Airflow open source project, and increases with each release of the same Airflow version. Gen 2 schema `composer-2.b.c-airflow-x.y.z`; Legacy Gen 1 schema `composer-1.b.c-airflow-x.y.z`.
- Gen 3 aliases (for example `composer-3-airflow-x.y`) do not automatically upgrade the Airflow version and build; the environment stays on the same build until you upgrade it, but still receives automatic infrastructure upgrades. Gen 2 and Legacy Gen 1 aliases do not provide automatic upgrades either. Aliases are resolved to the full format when the environment is created.
- Gen 3 images include new builds of supported Airflow versions and the environment gets Managed Airflow improvements automatically; in Gen 2 and Legacy Gen 1 you upgrade the environment to a later Managed Airflow version to get them.
- Environments past their support period still work and can be upgraded to a supported version; in some cases an upgrade is the only solution for a security vulnerability.
- Known issues in Airflow 3: warning messages in the logs of Airflow workloads (can be safely ignored); the `airflowctl` utility cannot easily be used from headless environments such as Airflow workers or Docker containers (apache/airflow issue 58230).
- Version-support statements on this page do not replace the list of images at https://docs.cloud.google.com/composer/docs/composer-versions, which holds the per-build support dates.
- The source also links to pricing pages and to per-generation pages for the features compared above; links are omitted.
- Naming: Managed Service for Apache Airflow was formerly Cloud Composer (Gen 3 / Gen 2 / Legacy Gen 1 = Cloud Composer 3 / 2 / 1).
- Source: https://docs.cloud.google.com/composer/docs/composer-3/run-apache-airflow-dag-gcloud (retrieved 2026-12-24): image version of the borrowed create example.
- Default version (Gen 3): "The default Airflow version for new Managed Airflow (Gen 3) environments is changed to Airflow 3.3.1 (`composer-3-airflow-3`)" (release note December 15, 2026, https://docs.cloud.google.com/composer/docs/release-notes, retrieved 2026-12-24). The `composer-3-airflow-3` alias appears in that release note and on the environment creation page (https://docs.cloud.google.com/composer/docs/composer-3/create-environments), but not in the version alias table of the versioning overview.
- Python 3.12.16: Airflow 3.3.1, 3.2.2 and 2.11.1 moved from Python 3.11.8 to 3.12.16 (release note December 2, 2026, https://docs.cloud.google.com/composer/docs/release-notes). The image list (https://docs.cloud.google.com/composer/docs/composer-versions, retrieved 2026-12-24) shows 3.12.16 for `composer-3-airflow-3.3.1-build.12`, `composer-3-airflow-3.2.2-build.16`, `composer-3-airflow-2.11.1-build.29`, `composer-2.19.0-airflow-2.11.1` and later. Existing environments keep Python 3.11.8 until you upgrade them.
- Source inconsistency: the comparison table above still shows Python 3.11.8 for Gen 2 and Gen 3 (the page's HTML says "Last updated 2026-12-21 UTC", checked 2026-12-24), while the release note and the image list say 3.12.16. The table is kept as written.
- Gen 2 new versions: "After April 2027, no new Managed Airflow Gen 2 versions will be released". You can continue using existing Gen 2 versions, upgrade to already released versions and create new Gen 2 environments with released versions within 12 months after their release date (18 months for extended upgrade timeline versions). The release note recommends migrating to Gen 3 and planning the upgrade to Airflow 3 (release note December 2, 2026, https://docs.cloud.google.com/composer/docs/release-notes, retrieved 2026-12-24).
- Gen 2 regions: new Gen 2 environments can no longer be created in Delhi (`asia-south2`), Dammam (`me-central2`), Tel Aviv (`me-west1`), Toronto (`northamerica-northeast2`) and Santiago (`southamerica-west1`). Existing Gen 2 environments in these regions aren't affected (release note December 4, 2026, https://docs.cloud.google.com/composer/docs/release-notes, retrieved 2026-12-24).

## Related

- [composer-overview.md](./composer-overview.md)
- [upgrade-environments.md](./upgrade-environments.md)
- [environment-architecture.md](./environment-architecture.md)
