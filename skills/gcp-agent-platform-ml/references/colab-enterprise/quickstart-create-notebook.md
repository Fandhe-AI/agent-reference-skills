---
source: https://docs.cloud.google.com/colab/docs/create-console-quickstart
---

# Quickstart: Create a Colab Enterprise notebook

Create a Colab Enterprise notebook in the Google Cloud console, run its code on a default runtime, and rename, import, or delete notebooks. The source describes Console steps only: on the Colab Enterprise **My notebooks** page, select a **Region** and click **New notebook**; open the notebook and click **Run cell** to run its code on the default runtime; rename or delete a notebook from its **Actions** menu, and import one with **Import** from your computer, Cloud Storage or a URL.

## Signature / Usage

The page has no code. Running code on the default runtime creates the default runtime (and first its default runtime template) when it doesn't exist yet. Without the permission to create a runtime template this fails with the following error. Snippet taken from https://docs.cloud.google.com/colab/docs/connect-to-runtime (troubleshooting, "Unable to connect to a default runtime"):

```text
Failed to connect to runtime
```

To resolve this issue, ask your administrator to grant you a role that includes the `aiplatform.notebookRuntimeTemplates.create` permission.

## Notes

- Required role: Colab Enterprise User (`roles/aiplatform.colabEnterpriseUser`) IAM role on the project, to create a notebook and run its code on a runtime; the permissions might also be available through custom roles or other predefined roles.
- One or more of the required roles includes the `dataform.repositories.list` permission. Users who are granted that permission or the Code Creator (`roles/dataform.codeCreator`) role in a project can list the names of code assets in that project by using the Dataform API or the Dataform command-line interface (CLI). Non-administrators using BigQuery Studio can only see code assets that they created or that were shared with them.
- The default runtime has end-user credentials enabled, so the first run shows a **Sign in** dialog that asks you to allow "See, edit, configure, and delete your Google Cloud data..."; the notebook code then has your access to Google Cloud.
- Import: the notebook must be fewer than 20 MB.
- Clean up: to avoid continued billing, delete the project that contains the resources, or keep the project and delete the notebook. Deleting a project deletes everything in it and loses custom project IDs; try the steps in a disposable project first.
- Former name: Vertex AI Colab Enterprise.
- Source: https://docs.cloud.google.com/colab/docs/create-console-quickstart (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/colab/docs/connect-to-runtime (retrieved 2026-11-28)

## Related

- [introduction.md](./introduction.md)
- [connect-to-runtime.md](./connect-to-runtime.md)
- [runtimes.md](./runtimes.md)
