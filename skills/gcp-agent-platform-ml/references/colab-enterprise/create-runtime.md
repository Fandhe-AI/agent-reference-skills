---
source: https://docs.cloud.google.com/colab/docs/create-runtime
---

# Create a runtime in Colab Enterprise

Create a runtime from a runtime template to run notebook code on a configuration different from the default. The source shows the Console, gcloud, and Terraform; this page keeps the gcloud form.

## Signature / Usage

### Create a runtime (gcloud, Linux, macOS, or Cloud Shell)

Replace `DISPLAY_NAME`, `RUNTIME_TEMPLATE_ID`, `PROJECT_ID`, and `REGION` (`REGION` is the region where you want your runtime; the Console steps say it must be in the same region as the notebook that uses it).

```bash
gcloud colab runtimes create --display-name="DISPLAY_NAME" \
    --runtime-template=RUNTIME_TEMPLATE_ID \
    --project=PROJECT_ID \
    --region=REGION
```

### Error: no capacity for the machine type

```text
No available zone found for runtime RUNTIME_ID
for machine type MACHINE_TYPE
with accelerator type: ACCELERATOR. Please try again later.
```

### Error: default runtime already exists

```text
Failed to create runtime

One click runtime already exists.
```

## Notes

- Required role: Colab Enterprise Admin (`roles/aiplatform.colabEnterpriseAdmin`) IAM role on the project.
- gcloud flags `--display-name`, `--runtime-template`, `--project`, and `--region` were checked against gcloud 593.0.0 help (`gcloud colab runtimes create`; there is also `--async`).
- When you create a runtime you automatically have the permissions to start and delete it.
- Troubleshooting from the source: insufficient quota (Colab Enterprise uses Compute Engine quota for runtimes; request a quota adjustment); no available zone found (no resources for your machine type configuration within the notebook's region; create a runtime in a different region, or a runtime template with a different machine type configuration and a runtime from it); one click runtime already exists (there can only be one default runtime per user, project, and region; connect to the existing default runtime or create a runtime from a non-default runtime template); unable to create a default runtime (ask your administrator for a role that includes `aiplatform.notebookRuntimeTemplates.create`).
- One or more of the required roles includes `dataform.repositories.list`; see the quickstart page for what this permission exposes.
- The source also shows the Console, the Windows PowerShell and cmd.exe variants of the command, and a Terraform sample (`google_colab_runtime`); the Terraform sample is left out because its text contains template placeholders (`{{index $.Vars ...}}`) instead of values.
- Former name: Vertex AI Colab Enterprise.
- Source: https://docs.cloud.google.com/colab/docs/create-runtime (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-runtime-template.md](./create-runtime-template.md)
- [runtimes.md](./runtimes.md)
- [connect-to-runtime.md](./connect-to-runtime.md)
