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
- Source: https://docs.cloud.google.com/managed-spark/docs/concepts/versioning/overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-cluster.md](./create-cluster.md)
- [components-overview.md](./components-overview.md)
