---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/support-policy
---

# Workbench image support policy

Workbench images are tested and qualified for running data science and ML workloads on Google Cloud. Supported images are actively patched with security updates (CVEs) and bug fixes. The policy applies to both VM images and custom container base images.

## Signature / Usage

The page shows no code. It says you can still create an instance from a specific deprecated image name. Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/workbench/instances/create (gcloud 593.0.0 help, create an instance from a VmImage name):

```bash
gcloud workbench instances create example-instance \
    --vm-image-project=cloud-notebooks-managed \
    --vm-image-name=workbench-instances-v20230925-debian-11-py310 \
    --machine-type=n1-standard-4 --location=us-central1-b
```

## Options / Props

### After deprecation

| Image type | After deprecation |
|---|---|
| VM images | Remain available in Compute Engine. |
| Custom container images | Persist indefinitely in the registry. |

## Notes

- Support duration: each image family is supported for 2 years from the date it becomes active. During the support window:
  - The image family is actively scanned for security vulnerabilities, and security fixes are applied on a regular basis.
  - Critical bugs are patched.
  - High-priority security and bug fixes are released on demand; lower-priority fixes are released on a regular cadence.
  - Fixes are delivered in minor releases (image names) within the image family; upgrade to the latest minor version to receive them.
  - No new breaking features are introduced.
  - All changes are recorded in the Image release notes.
- Deprecation: when a newer major version is released, the previous image family is eventually deprecated; each image family has a published release date and deprecation date. A deprecated image family no longer receives new versions or fixes, and it stops pointing to a latest image name. Existing instances keep running, and you can still create an instance from a specific deprecated image name. To keep receiving fixes, upgrade to an active image family.
- Moving to a new image family can change the OS, Python version, frameworks, and file paths; review the Image release notes and test before you upgrade across families.
- Contact: for technical support, contact Google Cloud Support. To request a new image feature or an added or upgraded package, file a request through Google Cloud Support and include the image family and the specific capability you need.
- The image name in the gcloud help example is only an example from the help; current image names are listed on https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/release-notes-image.
- The Python 3.10 (legacy) image families reached end of support on December 15, 2026. The image name in the example above (`...-debian-11-py310`) is a Debian 11 / Python 3.10 image, so use it only as an illustration of the syntax.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/release-notes (retrieved 2026-12-24)
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/support-policy (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/workbench/instances/create (gcloud 593.0.0 help)

## Related

- [image-versioning.md](./image-versioning.md)
- [images-overview.md](./images-overview.md)
