---
source: https://docs.cloud.google.com/managed-spark/docs/concepts/versioning/overview
---

# Image versioning overview

Images bundle the base operating system (Debian, Rocky Linux or Ubuntu), Google Cloud connectors and Apache Spark and Apache Hadoop components. Versioning lets you select a set of software versions at cluster creation.

## Signature / Usage

### Select an image version (gcloud)

Debian image example:

```bash
gcloud dataproc clusters create CLUSTER_NAME \
    --image-version=2.0 \
    --region=REGION
```

Ubuntu image example:

```bash
gcloud dataproc clusters create CLUSTER_NAME \
    --image-version=2.0-ubuntu18 \
    --region=REGION
```

Check the current version:

```bash
gcloud dataproc clusters describe CLUSTER_NAME \
    --region=REGION
```

### Select an image version (REST)

Set `SoftwareConfig.imageVersion` in a `clusters.create` request:

```text
POST /v1/projects/project-id/regions/us-central1/clusters/
```

```text
{
  "projectId": "project-id",
  "clusterName": "example-cluster",
  "config": {
    "configBucket": "",
    "gceClusterConfig": {
      "subnetworkUri": "default",
      "zoneUri": "us-central1-b"
    },
    "masterConfig": {
      ...
      }
    },
    "workerConfig": {
      ...
      }
    },
    "softwareConfig": {
      "imageVersion": "2.0"
    }
  }
}
```

### View image metadata

Adapted (not in the official docs): removed the backtick-quoted example inside the double-quoted `--filter` (backticks run command substitution in a shell) and the unmatched trailing double quote; the example value `2.2.16-debian12` is in Notes.

```bash
gcloud compute images list --project=PROJECT_NAME --filter="labels.goog-dataproc-version ~ ^IMAGE_VERSION"
```

Adapted (not in the official docs): removed the unmatched trailing double quote after `IMAGE_NAME`, which leaves an unterminated string in a shell.

```bash
gcloud compute images describe --project=PROJECT_NAME IMAGE_NAME
```

## Options / Props

### Maintained OS distributions

| OS Distribution Code | OS Distribution |
|---|---|
| debian12 | Debian 12 |
| debian10 | Debian 10 |
| debian11 | Debian 11 |
| rocky8 | Rocky Linux 8 |
| rocky9 | Rocky Linux 9 |
| ubuntu18 | Ubuntu 18.04 LTS |
| ubuntu20 | Ubuntu 20.04 LTS |
| ubuntu22 | Ubuntu 22.04 LTS |

### Previously supported OS distributions

| OS Distribution Code | OS Distribution | Last Patched (End of support) |
|---|---|---|
| debian9 | Debian 9 | July 10, 2020 |
| deb8 | Debian 8 | October 26, 2018 |

### Supported image versions

From the image version list (retrieved 2026-12-24). Debian image names are shown; Ubuntu and Rocky Linux variants of the same minor version have the same dates.

| Image version | Released on | Supported until | Available until |
|---|---|---|---|
| `4.0-debian13` | 2026/11/19 | 2028/11/30 | 2030/11/30 |
| `3.0-debian13` | 2026/07/15 | 2028/07/15 | 2030/07/15 |
| `2.3-debian12` | 2025/06/09 | 2027/06/09 | 2029/06/09 |
| `2.2-debian12` | 2023/12/08 | 2027/03/31 | 2027/12/31 |
| `2.1-debian11` | 2022/12/12 | 2026/03/31 | 2026/12/31 |

## Notes

- Image version format: `version_major.version_minor.version_sub_minor-os_distribution`.
- Specify `major.minor` for production or when component compatibility matters; the subminor and OS distribution are set automatically to the latest weekly release. Best practice is to omit the subminor version (it can be specified, for example `2.0.20`).
- The latest available Debian image version is the default. For Debian images the OS suffix can be omitted (`2.0` selects `2.0-debian10`); the OS suffix must be used for Rocky Linux or Ubuntu images (`2.0-ubuntu18`).
- New major versions follow major releases of Spark, Hadoop and other components or connectors; preview versions (`-RC` suffix) precede a new major version, are not for production, and component versions may be upgraded in the GA image. A new minor version's Debian image becomes the default for the major version. Subminor versions carry patches and component subminor upgrades.
- Support: minor image versions are supported for 24 months after initial GA release; after that, clusters on those image versions aren't eligible for support (to receive fixes, recreate the cluster on the latest supported subminor image version).
- Before August 16, 2018, image versions were built with Debian 8 and omitted the OS code (`version_major.version_minor.version_sub_minor`). Versions 0.1 and 0.2 (alpha / beta before 1.0 GA) aren't subject to the support policy.
- Clusters are not automatically updated when new images are released. Image metadata has a `previous-subminor` label set to `true` if the cluster is not on the latest subminor image version. Test applications on new image versions, particularly new major versions.
- Corrected from the official docs: the source writes ``--filter="labels.goog-dataproc-version ~ ^IMAGE_VERSION (such as `2.2.16-debian12`)"`` (backticks inside a double-quoted shell string run command substitution) and `gcloud compute images describe --project=PROJECT_NAME IMAGE_NAME"` (unmatched trailing double quote). An example `IMAGE_VERSION` is `2.2.16-debian12`.
- The REST example's request line is in its own `text` fence; its body uses `...` for elided instance group settings, so it is also shown as `text`.
- Naming: formerly Dataproc image versions.
- Source inconsistency: "Supported image versions" lists `4.0-debian13` and `3.0-debian13`, but the "Maintained OS distributions" table on the overview page has no `debian13` entry (https://docs.cloud.google.com/managed-spark/docs/concepts/versioning/overview and https://docs.cloud.google.com/managed-spark/docs/concepts/versioning/image-version-lists, retrieved 2026-12-24). On that date only this table was checked on the overview page; the rest of the content from that page is as of the retrieval date on its Source line below.
- Source inconsistency: the image version list shows `2.1-debian11` among the supported versions although its "Supported until" date (2026/03/31) has passed (https://docs.cloud.google.com/managed-spark/docs/concepts/versioning/image-version-lists, retrieved 2026-12-24).
- Source: https://docs.cloud.google.com/managed-spark/docs/concepts/versioning/overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

### Cluster image releases (November and December 2026)

These are cluster image versions, not serverless runtime versions (both use numbers such as `2.2.93`).

- Cluster image `4.0` is generally available since November 19, 2026, with Spark 4.2.0, Java 25 (Java 21 is included for backward compatibility) and Python 3.13. Apache Hudi isn't supported, and BigQuery Metastore, BigLake Metastore and Dataproc Metastore with Hive 4.2 aren't supported (direct Hive queries using these metastores are not supported). The image list notes that Lightning Engine on `4.0` is preview.
- New subminor cluster images: `3.0.7` and `4.0.2` (announced December 10, 2026); `2.2.93`, `2.3.42`, `3.0.8` and `4.0.3` (December 16, 2026).
- Cluster images `2.2.93`, `2.3.42`, `3.0.8` and `4.0.3` aren't default: the default image aliases still resolve to `2.2.90`, `2.3.39`, `3.0.7` and `4.0.2`. Specify the exact subminor image version (for example `2.3.42-debian12`) to use them.
- Cluster images `2.2.91`, `2.2.92`, `2.3.40` and `2.3.41` were rolled back (announced December 13, 2026).
- Cluster images `2.2.93` and `2.3.42` remove the standalone `/usr/local/bin/python3.9`. If you keep a custom copy of the Hue initialization action `hue.sh`, update it before upgrading. They also upgrade JupyterLab to `4.5.11` and Jupyter Server to `2.21.2`, so third-party JupyterLab 3 and `jupyter_server` 1.x extensions might need updates.
- **Breaking, cluster images `3.0.7-ml-ubuntu24` and `4.0.2-ml-ubuntu24`:** YARN cgroup v2 GPU isolation is enabled. GPU workloads running under YARN must request GPU resources through YARN or Spark GPU scheduling configurations (`yarn.nodemanager.resource-plugins.gpu.*`); containers without explicit GPU resource allocations don't get unrestricted host GPU access.
- Cluster image `4.0.2` bundles the Spark Bigtable connector (`spark-bigtable-spark4_2.13-0.10.2.jar`). Jobs that supply another `spark-bigtable` JAR with `--jars` or `--packages` might load the bundled `0.10.2` JAR first unless user classpath precedence is configured.
- Cluster images `3.0.7` and `4.0.2` also upgrade authentication and security JARs (Knox and Hive `opensaml` `4.2.0`, `pac4j` `5.7.10`, `xmlsectool` `3.0.0`, `oauth2-oidc-sdk` `10.1`, `HikariCP` `5.0.1`, and Hive Spring Framework `5.3.39` to `7.0.11` with `spring-ldap-core` `4.0.7`); custom plugins calling removed APIs directly might fail at runtime. They upgrade `kafka-clients` (`3.9.2`), `guava` (`33.7.2-jre`) and ZooKeeper `jackson-*` (`2.22.3` on `3.0.7`, `2.18.11` on `4.0.2`), and remove legacy unshaded libraries (`commons-lang` `2.6` in `4.0.2`; `kudu-client` in both).
- ML and Python changes in these images: `gradio` is removed from `3.0.7-ml-ubuntu24`; in `4.0.2-ml-ubuntu24`, `google-cloud-managed-mlflow` introduces an `mlflow >= 3.17.2` requirement; `4.0.2` aligns standard `numpy` (`2.5.4` to `2.4.6`) and upgrades `cryptography` (`50.0.2` to `51.0.1`).
- Some of the other compatibility changes in these images are noted on [cluster-properties.md](./cluster-properties.md) (Docker on YARN), [high-availability.md](./high-availability.md) (ZooKeeper AdminServer) and [bigquery.md](../spark-connectors-bigquery/bigquery.md) (query pushdown). This list is not exhaustive: see the December 10 and 16, 2026 release note entries and the per-image package tables: https://docs.cloud.google.com/managed-spark/docs/release-notes/image-library-upgrades
- Source: https://docs.cloud.google.com/managed-spark/docs/concepts/versioning/image-version-lists (retrieved 2026-12-24)
- Source: https://docs.cloud.google.com/managed-spark/docs/concepts/versioning/image-release-4.0 (retrieved 2026-12-24)
- Source: https://docs.cloud.google.com/managed-spark/docs/release-notes (retrieved 2026-12-24; entries of November 19 and December 10, 13 and 16, 2026)

## Related

- [create-cluster.md](./create-cluster.md)
- [components-overview.md](./components-overview.md)
