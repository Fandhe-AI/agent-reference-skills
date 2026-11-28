---
source: https://docs.cloud.google.com/colab/docs/introduction
---

# Introduction to Colab Enterprise

Colab Enterprise is a collaborative, managed notebook environment with the security and compliance capabilities of Google Cloud. It is part of Gemini Enterprise Agent Platform; its API methods are a subset of the Agent Platform API.

## Signature / Usage

### Create a runtime from a runtime template (gcloud)

Snippet taken from https://docs.cloud.google.com/colab/docs/create-runtime

```bash
gcloud colab runtimes create --display-name="DISPLAY_NAME" \
    --runtime-template=RUNTIME_TEMPLATE_ID \
    --project=PROJECT_ID \
    --region=REGION
```

## Options / Props

### Colab Enterprise compared with Colab

| Component | Colab Enterprise | Colab |
|---|---|---|
| Storage | Regional storage in Dataform | Google Drive storage, regionalized storage not supported |
| Access control | Managed by IAM | Managed through Google Drive sharing functionality |
| Security and networking | Google Cloud security and network functionality | Google Drive-based security, with the internet always available |
| Support | Google Cloud support | Send feedback or report a bug |

## Notes

- Features described in the source:
  - Share and collaborate: share notebooks (IPYNB files) with a single user, Google group, or Google Workspace domain; access is controlled through IAM.
  - Managed compute: Colab Enterprise provisions a runtime when you need it, starts it, and shuts it down when you no longer need it.
  - Configurable runtimes: use the default runtime or create a runtime template, choosing any available machine type, adding accelerators and specifying disk space.
  - Integrated with Agent Platform and BigQuery: embedded within the UI of these services; for example, create a notebook directly from the BigQuery editor, populated with a sample query.
  - Gemini in Colab Enterprise (a product in the Gemini for Google Cloud portfolio) helps write and generate code and fix errors.
  - Idle shutdown: runtimes shut down when inactive for a specific time period; the time can be changed or the feature turned off.
  - Credentials: by default notebooks use your user credentials to authenticate and authorize code that interacts with other Google Cloud services, so the notebook's code has the same level of access as the user.
  - Scheduling: run a notebook immediately for one time, or on a recurring schedule; results are stored in Cloud Storage.
  - CMEK can be used with Colab Enterprise runtimes, notebooks, and the Data Science Agent.
  - Access Transparency is supported; it can be enabled for a Google Cloud project that resides in an organization.
  - Compute Engine reservations help make sure runtimes have enough VM resources (memory and vCPUs, optional GPUs and Local SSD disks).
- Limitation: the file size of imported notebooks is limited to approximately 20 MB; working with a notebook that is near the size limit can impact performance. See also https://docs.cloud.google.com/colab/docs/quotas.
- Colab Enterprise is different from Colaboratory (https://colab.google/), which is still available.
- Former name: Vertex AI Colab Enterprise. The product is now called Gemini Enterprise Agent Platform Colab Enterprise.
- The source links to the notebook gallery, quotas and limits, reservations, CMEK, scheduling and Gemini code assistance pages; these are not part of this category. BigQuery itself is covered by `gcp-bigquery`.
- Source: https://docs.cloud.google.com/colab/docs/introduction (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/colab/docs/create-runtime (retrieved 2026-11-28)

## Related

- [runtimes.md](./runtimes.md)
- [quickstart-create-notebook.md](./quickstart-create-notebook.md)
- [idle-shutdown.md](./idle-shutdown.md)
- [access-control.md](./access-control.md)
