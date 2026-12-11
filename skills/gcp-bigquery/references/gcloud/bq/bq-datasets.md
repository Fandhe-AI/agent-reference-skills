---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/bq/datasets
---

# gcloud bq datasets

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha bq datasets config export

Adapted (not in the official docs): in this help text, the `export` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha bq datasets config export - export the configuration for a
        Google BigQuery dataset

SYNOPSIS
    gcloud alpha bq datasets config export ([DATASET]] --all)
        [--path=PATH; default="-"] [--resource-format=RESOURCE_FORMAT]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To export the configuration for a dataset, run:

        $ gcloud alpha bq datasets config export my-dataset \
            --project=PROJECT_ID

    To export the configuration for a dataset to a file, run:

        $ gcloud alpha bq datasets config export my-dataset \
            --path=/path/to/dir/ \
            --project=PROJECT_ID

    To export the configuration for a dataset in Terraform HCL format, run:

        $ gcloud alpha bq datasets config export my-dataset \
            --resource-format=terraform \
            --project=PROJECT_ID

    To export the configurations for all datasets within a project, run:

        $ gcloud alpha bq datasets config export --all \
            --project=PROJECT_ID
```

### gcloud alpha bq datasets create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha bq datasets create - create a new BigQuery dataset

SYNOPSIS
    gcloud alpha bq datasets create DATASET [--description=DESCRIPTION]
        [--overwrite] [--permissions-file=[PERMISSIONS_FILE,...]]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command creates a dataset with ID my-dataset

        $ gcloud alpha bq datasets create my-dataset \
            --description 'My New Dataset' \
            --project=PROJECT_ID

    The following command creates a dataset with ID my-other-dataset,
    overwritting destination if it exists:

        $ gcloud alpha bq datasets create my-other-dataset \
            --description 'My Other Dataset' --overwrite \
            --project=PROJECT_ID
```

### gcloud alpha bq datasets delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`DATASET_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha bq datasets delete - delete a BigQuery dataset

SYNOPSIS
    gcloud alpha bq datasets delete DATASET [--remove-tables]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command deletes a dataset with ID DATASET_ID

        $ gcloud alpha bq datasets delete DATASET_ID \
            --project=PROJECT_ID
```

### gcloud alpha bq datasets describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`DATASET_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha bq datasets describe - describe a BigQuery dataset

SYNOPSIS
    gcloud alpha bq datasets describe DATASET [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command fetches details about a dataset with ID DATASET_ID

        $ gcloud alpha bq datasets describe DATASET_ID \
            --project=PROJECT_ID
```

### gcloud alpha bq datasets list

```text
NAME
    gcloud alpha bq datasets list - list all BigQuery datasets in a project

SYNOPSIS
    gcloud alpha bq datasets list [--all] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command list all datasets in current project (including
    hidden)

        $ gcloud alpha bq datasets list --all
```

### gcloud alpha bq datasets update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`DATASET_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha bq datasets update - update a BigQuery dataset

SYNOPSIS
    gcloud alpha bq datasets update DATASET [--description=DESCRIPTION]
        [--permissions-file=[PERMISSIONS_FILE,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command updates the description on a dataset with ID
    DATASET_ID

        $ gcloud alpha bq datasets update DATASET_ID \
            --description 'My New Dataset Description' \
            --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha bq datasets config export` | `DATASET` | POSITIONAL ARGUMENTS | ID of the dataset or fully qualified identifier for the dataset. |
| `gcloud alpha bq datasets config export` | `--all` | POSITIONAL ARGUMENTS | Retrieve all resources within the project. |
| `gcloud alpha bq datasets config export` | `--path=PATH` | FLAGS | Path of the directory or file to output configuration(s). Default: "-". |
| `gcloud alpha bq datasets config export` | `--resource-format=RESOURCE_FORMAT` | FLAGS | Format of the configuration to export. |
| `gcloud alpha bq datasets create` | `DATASET` | POSITIONAL ARGUMENTS | ID of the dataset or fully qualified identifier for the dataset. |
| `gcloud alpha bq datasets create` | `--description=DESCRIPTION` | FLAGS | Description of the dataset. |
| `gcloud alpha bq datasets create` | `--overwrite` | FLAGS | Overwrite if the resource already exists. |
| `gcloud alpha bq datasets create` | `--permissions-file=[PERMISSIONS_FILE,...]` | FLAGS | A local yaml or JSON file containing the access permissions specifying who is allowed to access the data. |
| `gcloud alpha bq datasets delete` | `DATASET` | POSITIONAL ARGUMENTS | ID of the dataset or fully qualified identifier for the dataset. |
| `gcloud alpha bq datasets delete` | `--remove-tables` | FLAGS | Remove the dataset even if it contains one or more tables. |
| `gcloud alpha bq datasets describe` | `DATASET` | POSITIONAL ARGUMENTS | ID of the dataset or fully qualified identifier for the dataset. |
| `gcloud alpha bq datasets list` | `--all` | FLAGS | List even hidden datasets. |
| `gcloud alpha bq datasets list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha bq datasets list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha bq datasets list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha bq datasets list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha bq datasets update` | `DATASET` | POSITIONAL ARGUMENTS | ID of the dataset or fully qualified identifier for the dataset. |
| `gcloud alpha bq datasets update` | `--description=DESCRIPTION` | FLAGS | Description of the dataset. |
| `gcloud alpha bq datasets update` | `--permissions-file=[PERMISSIONS_FILE,...]` | FLAGS | A local yaml or JSON file containing the access permissions specifying who is allowed to access the data. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `export` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`DATASET_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/bq/datasets (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
