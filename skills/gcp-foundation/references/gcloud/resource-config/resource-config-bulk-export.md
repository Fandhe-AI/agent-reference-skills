---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/resource-config/bulk-export
---

# gcloud resource-config bulk-export

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta resource-config bulk-export

Adapted (not in the official docs): in this help text, the `bulk-export` example names the target project with the `PROJECT_ID` placeholder, also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta resource-config bulk-export - export configurations for all
        assets within the specified project, organization, or folder

SYNOPSIS
    gcloud beta resource-config bulk-export
        [--on-error=ON_ERROR; default="ignore"] [--path=PATH; default="-"]
        [--resource-format=RESOURCE_FORMAT]
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [--storage-path=STORAGE_PATH | --resource-types=[RESOURCE_TYPE,...]
          | --resource-types-file=RESOURCE_TYPE_FILE] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To export all resources in a project to a local directory, run:

        $ gcloud beta resource-config bulk-export --path=/path/to/dir/ \
            --project=PROJECT_ID

    To export all resources in a organization to stdout, run:

        $ gcloud beta resource-config bulk-export --organization=12345 \
            --path=-

    To export all resources in a folder to stdout in Terraform format, run:

        $ gcloud beta resource-config bulk-export --folder=12345 \
            --resource-format=terraform

    To export all resources in a project to stdout, using a custom Google
    Storage bucket for interim results, run:

        $ gcloud beta resource-config bulk-export --project=PROJECT_ID \
            --storage-path='gs://your-bucket-name/your/prefix/path'

    To export all Storage Bucket and Compute Instances resources in project
    PROJECT_ID to stdout, run:

        $ gcloud beta resource-config bulk-export --project=PROJECT_ID \
            --resource-types=storage.cnrm.cloud.google.com/StorageBucket,ComputeInstance

    To export all resource types in file 'types-file.txt' in project PROJECT_ID
    to stdout, run:

        $ gcloud beta resource-config bulk-export --project=PROJECT_ID \
            --resource-types-file=types-file.txt
```

### gcloud alpha resource-config bulk-export

```text
NAME
    gcloud alpha resource-config bulk-export - export configurations for all
        assets within the specified project, organization, or folder

SYNOPSIS
    gcloud alpha resource-config bulk-export
        [--on-error=ON_ERROR; default="ignore"] [--path=PATH; default="-"]
        [--resource-format=RESOURCE_FORMAT]
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [--storage-path=STORAGE_PATH | --resource-types=[RESOURCE_TYPE,...]
          | --resource-types-file=RESOURCE_TYPE_FILE] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta resource-config bulk-export` | `--on-error=ON_ERROR` | FLAGS | Determines behavior when a recoverable error is encountered while exporting a resource. Default: "ignore". |
| `gcloud beta resource-config bulk-export` | `--path=PATH` | FLAGS | Path of the directory or file to output configuration(s). Default: "-". |
| `gcloud beta resource-config bulk-export` | `--resource-format=RESOURCE_FORMAT` | FLAGS | Format of the configuration to export. |
| `gcloud beta resource-config bulk-export` | `--folder=FOLDER` | FLAGS | Folder ID |
| `gcloud beta resource-config bulk-export` | `--organization=ORGANIZATION` | FLAGS | Organization ID |
| `gcloud beta resource-config bulk-export` | `--project=PROJECT` | FLAGS | Project ID |
| `gcloud beta resource-config bulk-export` | `--storage-path=STORAGE_PATH` | FLAGS | Google Cloud Storage path where a Cloud Asset Inventory export will be stored, example: gs://your-bucket-name/your/prefix/path |
| `gcloud beta resource-config bulk-export` | `--resource-types=[RESOURCE_TYPE,...]` | FLAGS | List of Config Connector KRM Kinds to export. |
| `gcloud beta resource-config bulk-export` | `--resource-types-file=RESOURCE_TYPE_FILE` | FLAGS | A comma (',') or newline ('\\n') separated file containing the list of Config Connector KRM Kinds to export. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs: `bulk-export` only reads the configurations of existing assets and writes them to `--path` (a local directory or stdout) or to the `--storage-path` bucket; it does not change the assets. The `gcloud help` examples name the project with a valid-looking ID (such as `my-project`) or leave it to the `core/project` property, so a copied command would export a project you did not choose; the examples here use `--project=PROJECT_ID`, the placeholder for the project to export. Replace it with the ID of that project, and replace the other example values (`--organization=12345`, `--folder=12345`, the bucket name, the types file) with yours.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/resource-config/bulk-export (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
