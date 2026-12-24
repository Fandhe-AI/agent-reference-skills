---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/image-versioning
---

# Workbench image versioning and lifecycle

How Workbench image versions are numbered and how VM images and custom container images move through their lifecycle. Images use a major version (image family) and a minor version (image name).

## Signature / Usage

The page shows no code. VM images are chosen by image family (or name) in the `cloud-notebooks-managed` project. Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/workbench/instances/create (gcloud 593.0.0 help, create an instance from a VmImage family):

```bash
gcloud workbench instances create example-instance \
    --vm-image-project=cloud-notebooks-managed \
    --vm-image-family=workbench-instances \
    --machine-type=n1-standard-4 --location=us-central1-b
```

## Options / Props

### VM images: Active

VM images are published in the `cloud-notebooks-managed` image project at `projects/cloud-notebooks-managed/global/images/family/IMAGE_FAMILY`.

| Image family | OS | Python | Kernels | CUDA | Release date | End of support |
|---|---|---|---|---|---|---|
| `workbench-instances-2603` (26.03) | Debian 12 | 3.12 | Single Kernel: Python 3.12, TensorFlow 2.21.0, PyTorch 2.12.1 | 13.0 | March 2026 | March 2028 |

### VM images: End of support

| Image family | OS | Python | Kernels | CUDA | Release date | End of support |
|---|---|---|---|---|---|---|
| `workbench-instances` (Legacy) | Debian 11 | 3.10 | Multiple Kernels: Python 3.10, TensorFlow 2.11.0, PyTorch 1.13.1 | 11.8 | July 2023 | December 2026 |

### Custom container base images: Active

| Image family | Variant | OS | Python | Kernels | CUDA | Release date | End of support |
|---|---|---|---|---|---|---|---|
| `workbench-container-2606` | Standard | Ubuntu 24.04 | 3.12 | Single Kernel: Python 3.12, TensorFlow 2.21.0, PyTorch 2.12.1 | 12.8.1 | June 2026 | June 2028 |
| `workbench-container-slim-2606` | Slim | Ubuntu 24.04 | 3.12 | Single Kernel: Python 3.12, TensorFlow 2.21.0, PyTorch 2.12.1 | N/A | June 2026 | June 2028 |

### Custom container base images: End of support

| Image family | Variant | OS | Python | Kernels | CUDA | Release date | End of support |
|---|---|---|---|---|---|---|---|
| `workbench-container` | Standard | Ubuntu 24.04 | 3.10 | Multiple Kernels: Python 3.10, TensorFlow 2.11.0, PyTorch 1.13.1 | 12.8.1 | August 2024 | December 2026 |
| `workbench-container-slim` | Slim | Ubuntu 24.04 | 3.10 | Single Kernel: Python 3.10, TensorFlow 2.11.0, PyTorch 1.13.1 | N/A | August 2024 | December 2026 |

## Notes

- Versioning: the image family (major version) uses calendar versioning (`YYMM`), for example `workbench-instances-2603` (2603); the image name (minor version) uses date versioning in the form `YYYYMMDD-HHMM-rcX`, for example `20260629-1557-rc0`, and is a point release within an image family, such as a bug fix or security patch.
- Legacy milestone versioning: releases built upon Debian 11 and earlier use milestone versioning, for example `m144`; releases built upon Debian 12 and later use calendar and date versioning.
- Lifecycle: **Active**, the image family is fully supported and receives security and bug fixes and points to its latest active image name; **End of support**, the image family no longer receives new versions or fixes. "You can still create instances from a specific deprecated image name, but you should upgrade to an active image family."
- A new image family marks a significant change (new operating system, Python version, or framework baseline); a larger or potentially breaking change ships as a new family while the previous one keeps receiving updates. Each family points to its latest image name.
- Release cadence: actively maintained image names are updated approximately weekly; timing varies and some releases contain only security or dependency updates. To keep a known, stable image name for a deployment, pin to a specific minor version and upgrade on your own schedule.
- Each image family has a release date (when the major version became available) and a deprecation date (after which it no longer receives new versions or fixes).
- Custom container base images use the same family / name versioning: for example `workbench-container-2606` and `workbench-container-2606:20260629-1557-rc0`.
- Container host image: a single family `workbench-container-host` in the `cloud-notebooks-managed` project that closely tracks the latest production-ready Container-Optimized OS (COS) version, each version a date version such as `20260701-2130-rc0`. You can't pin the host version when you create an instance; new instances use the latest host image.
- Python 3.10 (legacy) images: `workbench-instances`, `workbench-container` and `workbench-container-slim` reached end of support on December 15, 2026 (release notes). These families receive no new versions, security updates (CVEs) or bug fixes. For the VM image family, existing instances keep running and you can still create an instance from a specific image name, but this isn't recommended. For the base container families, previously published image tags remain available in Artifact Registry; to keep receiving fixes, update your derivative container's `FROM` statement to an active base image family and rebuild your custom container. Upgrade to an actively supported family, such as `workbench-instances-2603` (VM images; needs `--image-family`, see [upgrade.md](./upgrade.md)) or `workbench-container-2606` (custom containers).
- The `gcloud` example above uses `workbench-instances`, one of those end-of-support families; for new instances, use `workbench-instances-2603`.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/release-notes (retrieved 2026-12-24)
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/image-versioning (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/workbench/instances/create (gcloud 593.0.0 help)

## Related

- [images-overview.md](./images-overview.md)
- [support-policy.md](./support-policy.md)
- [upgrade.md](./upgrade.md)
