---
source: https://docs.cloud.google.com/colab/docs/connect-to-runtime
---

# Connect to a runtime

A notebook must be connected to a runtime to run code. There are three ways to connect: to the default runtime, to an existing runtime, or to a newly created runtime. The source describes Console steps only (the notebook's **Connect** button, or **Additional connection options > Connect to a runtime** for an existing or a new runtime); its troubleshooting error texts are kept below.

## Signature / Usage

### Unable to connect to a default runtime

Occurs when you connect to a default runtime and there isn't an existing default runtime template:

```text
Failed to connect to runtime
```

Colab Enterprise first creates a default runtime template and then the default runtime; without the permissions required to create a runtime template it can create neither. Ask your administrator for a role that includes `aiplatform.notebookRuntimeTemplates.create`.

### Unable to create a runtime: unavailable resources

```text
No available zone found for runtime RUNTIME_ID
for machine type MACHINE_TYPE
with accelerator type: ACCELERATOR. Please try again later.
```

No resources are available for your machine type configuration within the notebook's region. Create a runtime in a different region, or create a runtime template with a different machine type configuration and a runtime based on it.

### Unable to create a runtime: default runtime already exists

```text
Failed to create runtime

One click runtime already exists.
```

There can only be one default runtime per user, project, and region. Connect to the existing default runtime or create a runtime from a non-default runtime template.

## Notes

- Required roles: Colab Enterprise User (`roles/aiplatform.colabEnterpriseUser`) on the project to connect to the default runtime or to an existing runtime; Colab Enterprise Admin (`roles/aiplatform.colabEnterpriseAdmin`) on the project to create a runtime and connect to it. One or more of these roles includes `dataform.repositories.list` (see quickstart-create-notebook.md for what this permission exposes).
- When you run code in a notebook for the first time, Colab Enterprise connects to the default runtime unless you specify another one.
- The first connection to a runtime with end-user credentials enabled shows a **Sign in** dialog; selecting "See, edit, configure, and delete your Google Cloud data..." grants Colab Enterprise access to your user credentials. To use a runtime that doesn't have access to your user credentials, create a runtime template without end-user credentials enabled.
- Switch to GPU: if your administrator has enabled default runtimes with GPU, or your user account has the `aiplatform.notebookRuntimeTemplates.create` permission, you can click **Switch to GPU** after connecting to the default runtime.
- When you create a runtime, you automatically have the permissions to delete (`aiplatform.googleapis.com/notebookRuntimes.delete`) and start (`aiplatform.googleapis.com/notebookRuntimes.start`) that runtime.
- Other troubleshooting from the source:
  - Browser blocks third party cookies: allow the `DATALAB_TUNNEL_TOKEN` third party cookie from the domain `*.aiplatform-notebook.googleusercontent.com`.
  - Network blocks outbound traffic to notebook domains: allow outbound traffic to `*.aiplatform-notebook.cloud.google.com` and `*aiplatform.googleapis.com`.
  - Notebook slow to connect: the `Connecting` message can remain for a few minutes while Agent Platform allocates a new VM instance; wait a few more minutes.
  - Unable to create a default runtime: Colab Enterprise first creates a default runtime template; without the permissions to create a runtime template it can't create the default runtime. Ask for a role that includes `aiplatform.notebookRuntimeTemplates.create`.
- Former name: Vertex AI Colab Enterprise.
- Source: https://docs.cloud.google.com/colab/docs/connect-to-runtime (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [runtimes.md](./runtimes.md)
- [create-runtime.md](./create-runtime.md)
- [create-runtime-template.md](./create-runtime-template.md)
- [quickstart-create-notebook.md](./quickstart-create-notebook.md)
