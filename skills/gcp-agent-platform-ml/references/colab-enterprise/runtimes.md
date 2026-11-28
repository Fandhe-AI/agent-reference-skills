---
source: https://docs.cloud.google.com/colab/docs/runtimes
---

# Runtimes and runtime templates

A runtime is a Google-provisioned VM that runs the code in your notebook (IPYNB file). A runtime template is a VM configuration (machine type, network, public internet access and so on); a runtime's VM is created from a template. Workflow: create a runtime template, create a runtime from it, connect from your notebook.

## Signature / Usage

### Change a runtime template's Python version (REST)

Use the Console or the REST API (`notebookRuntimeTemplates.patch`). Replace `REGION`, `PROJECT_ID`, `NOTEBOOK_RUNTIME_TEMPLATE_ID`, and `RELEASE_NAME` (for example `py311` for the Python 3.11 image; leave it empty for `Latest`).

HTTP method and URL:

```text
PATCH https://REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/notebookRuntimeTemplates/NOTEBOOK_RUNTIME_TEMPLATE_ID?updateMask=software_config.colab_image.release_name
```

Adapted (not in the official docs): the request body keys are quoted so that the body is valid JSON.

```json
{
  "softwareConfig": {
    "colabImage": {
      "releaseName": "RELEASE_NAME"
    }
  }
}
```

Save the body in `request.json`, then run:

```bash
curl -X PATCH \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/notebookRuntimeTemplates/NOTEBOOK_RUNTIME_TEMPLATE_ID?updateMask=software_config.colab_image.release_name"
```

## Options / Props

### Default runtime specifications

| Specification | Default | Default with GPU |
|---|---|---|
| Python version | Latest available (currently Python 3.13) | Latest available (currently Python 3.13) |
| Machine type | `e2-standard-4` | Depends on regional availability. See [Specifications](https://docs.cloud.google.com/colab/docs/default-runtimes-with-gpus#specifications). |
| Accelerator | None | Depends on regional availability. See [Specifications](https://docs.cloud.google.com/colab/docs/default-runtimes-with-gpus#specifications). |
| Boot disk | 100 GiB SSD persistent disk (`pd-ssd`) | 100 GiB SSD persistent disk (`pd-ssd`) |
| Data disk | 100 GiB standard persistent disk (`pd-standard`) | Depends on regional availability. See [Specifications](https://docs.cloud.google.com/colab/docs/default-runtimes-with-gpus#specifications). |
| Idle shutdown | Enabled, set to 180 minutes | Enabled, set to 180 minutes |
| Network | Your project's default Virtual Private Cloud network | Your project's default Virtual Private Cloud network |
| Public internet access | Enabled | Enabled |
| End user credential authentication | Enabled | Enabled |
| Auto deletion | Automatic deletion 18 hours after creation | Automatic deletion 18 hours after creation |

### Supported Python versions

| Python version | End of patch and support date | End of availability date |
|---|---|---|
| Python 3.13 | To be determined | To be determined |
| Python 3.12 | To be determined | To be determined |
| Python 3.11 | To be determined | To be determined |
| Python 3.10 | February 23, 2026 | August 17, 2026 |

## Notes

- Runtime template configuration (as listed in the source): region (choose the region where your notebook is; runtimes created from a template are in the same region as the template, and the notebook and runtime must be in the same region); machine type; data disk type and size (the boot disk is a 100 GiB SSD persistent disk and can't be configured); accelerators (availability is based on the machine type and region); network (your network or the project's default VPC network); idle shutdown (enabled by default, 180 minutes of inactivity; change the minutes or disable it); public internet access (can be turned off, and notebooks that use runtimes from that template then have no access to the public internet); end-user credential authentication (enabled by default to give the notebook access to ADC with the credentials of whoever runs the notebook; if not enabled, authenticate the user through the notebook's code).
- Corrected from the official docs: the request body was `{ softwareConfig: { colabImage: { releaseName: "RELEASE_NAME" } } }` with unquoted keys, which is not valid JSON. Field names match the `aiplatform.v1` Discovery document (`softwareConfig.colabImage.releaseName`).
- The `updateMask` query value `software_config.colab_image.release_name` in the URL is verbatim from the source; it is the proto (snake_case) path, as in the list of updatable fields in the Discovery description of `notebookRuntimeTemplates.patch`. The Discovery document declares this query parameter with format `google-fieldmask`, which the Discovery type and format summary (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-28) describes as "A string where field names are separated by a comma. Field names are represented in lower-camel naming conventions."; in that form the path is `softwareConfig.colabImage.releaseName`, the same names as the request body. Neither source says whether the server also accepts the snake_case path.
- After a Python version's end of patch and support date: you can't create runtime templates that use it; existing templates that use it are automatically upgraded to the latest available Python version; existing runtimes are no longer upgradeable; runtimes stop functioning six months after their most recent upgrade, or if not upgraded, six months after they were created. To request an extension until the end of availability date, contact your Google Cloud account representative.
- After the end of availability date: the Python version isn't available in Colab Enterprise, even for users who were granted an extension, and existing templates that use it are automatically upgraded to the latest available Python version.
- Only one default runtime without accelerators and one default runtime with accelerators are allowed for each user per project, per region. Default runtimes are created from a default runtime template (created first if the project has none in the region).
- The Colab Enterprise User role (`roles/aiplatform.colabEnterpriseUser`) doesn't include `aiplatform.notebookRuntimeTemplates.create`, so creating the first default runtime needs a role that includes it.
- Setting a template as the default requires `aiplatform.notebookRuntimeTemplates.setDefault`, included in `roles/aiplatform.colabEnterpriseAdmin` and `roles/aiplatform.notebookRuntimeAdmin`. New runtimes from the default template are deleted 18 hours after creation. Templates that were previously default become user-defined, and new runtimes created from them are automatically deleted after 6 months. Existing runtimes aren't affected.
- When a runtime is deleted, changes to its files and uploaded files are not preserved.
- Default runtime templates created in May 2025 or earlier might use Python 3.10; to move to the latest Python, delete the default runtime template so that a new one is created. Changing the Python version of an existing runtime isn't supported; create a new runtime from a template with the version you want.
- Runtimes are regional and exclusive to a user; sharing a notebook doesn't share the runtime. Users can create their own runtimes from the same template, and a template can be shared with users. Connecting multiple notebooks to one runtime is not recommended (shared compute, shared package state).
- Charges: processing by machine type and accelerators, plus boot disk and data disk storage (deleted with the runtime). While a runtime is shut down there are no compute charges, but disk storage is charged. There are no charges for creating or storing templates. See the Colab Enterprise pricing page.
- Source inconsistency: this page says a template can be edited in the Console and its Python version changed by REST, while the idle shutdown page says a template's configuration can't be changed after creation (see idle-shutdown.md).
- The source also shows Console steps (editing a template, setting the default) and PowerShell for the PATCH request.
- Former name: Vertex AI Colab Enterprise.
- Source: https://docs.cloud.google.com/colab/docs/runtimes (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-runtime-template.md](./create-runtime-template.md)
- [create-runtime.md](./create-runtime.md)
- [connect-to-runtime.md](./connect-to-runtime.md)
- [idle-shutdown.md](./idle-shutdown.md)
