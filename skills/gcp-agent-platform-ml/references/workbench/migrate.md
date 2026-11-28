---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/migrate
---

# Migrate data to a new Workbench instance

Migrate data and files from an existing Workbench instance to a new one, for example when you can't upgrade the environment of the existing instance. The page describes the Cloud Storage and terminal method.

## Signature / Usage

On the old instance (JupyterLab **File > New > Terminal**), copy all of the files from the instance's `/home/jupyter/` directory to a directory in a Cloud Storage bucket:

```bash
gcloud storage cp /home/jupyter/* gs://BUCKET_NAMEPATH --recursive
```

On the new instance, open a terminal the same way and restore the files to `/home/jupyter/`:

```bash
gcloud storage cp gs://BUCKET_NAMEPATH* /home/jupyter/ --recursive
```

## Notes

- Replacements in the source: `BUCKET_NAME`, the name of your Cloud Storage bucket; `PATH`, the path to the directory where you want to copy your files, for example `/copy/jupyter/`. The commands write the two joined as `BUCKET_NAMEPATH`.
- Migration options listed in the source: use GitHub (copy data and files to a GitHub repository by using the Git extension for JupyterLab); use Cloud Storage and the terminal (this page); use Cloud Storage within JupyterLab notebooks (run the copy commands within the instances' notebook cells).
- Requirements: you must have terminal access to the instance. Terminal access is manually set when you create an instance and cannot be changed after the instance is created.
- Before you begin: create a Cloud Storage bucket in the same project where the instance is located.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/migrate (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [upgrade.md](./upgrade.md)
- [create.md](./create.md)
