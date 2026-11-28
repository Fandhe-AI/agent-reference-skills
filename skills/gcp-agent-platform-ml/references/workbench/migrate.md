---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/migrate
---

# Migrate data to a new Workbench instance

Migrate data and files from an existing Workbench instance to a new one, for example when you can't upgrade the environment of the existing instance. The page describes the Cloud Storage and terminal method.

## Signature / Usage

On the old instance (JupyterLab **File > New > Terminal**), copy all of the files from the instance's `/home/jupyter/` directory, including hidden files and directories such as `.local` and `.jupyter`, to a directory in a Cloud Storage bucket:

Adapted (not in the official docs): added `shopt -s dotglob` before the source's command. Without it, bash expands `/home/jupyter/*` without the names that begin with `.`, so the hidden files and directories directly under `/home/jupyter/` are not copied.

```bash
shopt -s dotglob
gcloud storage cp /home/jupyter/* gs://BUCKET_NAMEPATH --recursive
```

On the new instance, open a terminal the same way and restore the files to `/home/jupyter/`:

```bash
gcloud storage cp gs://BUCKET_NAMEPATH* /home/jupyter/ --recursive
```

## Notes

- Replacements in the source: `BUCKET_NAME`, the name of your Cloud Storage bucket; `PATH`, the path to the directory where you want to copy your files, for example `/copy/jupyter/`. The commands write the two joined as `BUCKET_NAMEPATH`.
- Migration options listed in the source: use GitHub (copy data and files to a GitHub repository by using the Git extension for JupyterLab); use Cloud Storage and the terminal (this page); use Cloud Storage within JupyterLab notebooks (run the copy commands within the instances' notebook cells).
- Corrected from the official docs: the source copies "all of the files" with `gcloud storage cp /home/jupyter/* gs://BUCKET_NAMEPATH --recursive`. In bash, "When a pattern is used for filename expansion, the character ‘.’ at the start of a filename or immediately following a slash must be matched explicitly, unless the shell option dotglob is set." (https://www.gnu.org/software/bash/manual/html_node/Filename-Expansion.html, retrieved 2026-11-28), so the top-level hidden items (for example user-installed libraries under `.local` and the `.jupyter` settings) were skipped. With `dotglob` set, "Bash includes filenames beginning with a ‘.’ in the results of filename expansion" (https://www.gnu.org/software/bash/manual/html_node/The-Shopt-Builtin.html, retrieved 2026-11-28). The copied layout is unchanged: each top-level item becomes `gs://BUCKET_NAMEPATH<item>`, so the restore command is kept as the source writes it.
- The restore command `gs://BUCKET_NAMEPATH*` is a cloud wildcard expanded by gcloud (bash leaves it unchanged because it matches no local file). In the gcloud 593.0.0 source (`googlecloudsdk/command_lib/storage/wildcard_iterator.py`) the pattern is matched with Python `fnmatch.translate`, which does not treat a leading `.` specially, so the hidden items are restored too. `shopt` is a bash builtin, so the backup assumes that the terminal runs bash. The two `gcloud` commands were checked with the gcloud 593.0.0 parser only; they were not run.
- Caution: with `dotglob` the backup also copies hidden files that can hold credentials, such as `.ssh`, `.config/gcloud` or `.git-credentials`, if they exist. Limit access to the bucket path, or exclude those items before copying.
- Requirements: you must have terminal access to the instance. Terminal access is manually set when you create an instance and cannot be changed after the instance is created.
- Before you begin: create a Cloud Storage bucket in the same project where the instance is located.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/migrate (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [upgrade.md](./upgrade.md)
- [create.md](./create.md)
