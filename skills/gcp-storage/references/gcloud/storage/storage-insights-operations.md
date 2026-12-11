---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/storage/insights/operations
---

# gcloud storage insights operations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha storage insights operations cancel

Adapted (not in the official docs): in this help text, the `cancel` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`OPERATION_NAME_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha storage insights operations cancel - cancel an insights
        operation

SYNOPSIS
    gcloud alpha storage insights operations cancel OPERATION_NAME
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To cancel the operation "12345" in "us-central1" for the project
    "my-project", run:

        $ gcloud alpha storage insights operations cancel \
            projects/PROJECT_ID/locations/us-central1/operations/OPERATION_NAME_ID
```

### gcloud alpha storage insights operations describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`OPERATION_NAME_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha storage insights operations describe - describe an insights
        operation

SYNOPSIS
    gcloud alpha storage insights operations describe OPERATION_NAME
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe the operation "12345" in "us-central1" for the project
    "my-project", run:

        $ gcloud alpha storage insights operations describe \
            projects/PROJECT_ID/locations/us-central1/operations/OPERATION_NAME_ID
```

### gcloud alpha storage insights operations list

```text
NAME
    gcloud alpha storage insights operations list - list insights operations

SYNOPSIS
    gcloud alpha storage insights operations list PARENT_RESOURCE_NAME
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all operations in "us-central1" for the project "my-project", run:

        $ gcloud alpha storage insights operations list \
            projects/my-project/locations/us-central1

    To list operations in JSON format, run:

        $ gcloud alpha storage insights operations list \
            projects/my-project/locations/us-central1 --format=json
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha storage insights operations cancel` | `OPERATION_NAME` | POSITIONAL ARGUMENTS | The operation name in the format "projects/PROJECT/locations/LOCATION/operations/OPERATION\_ID". |
| `gcloud alpha storage insights operations describe` | `OPERATION_NAME` | POSITIONAL ARGUMENTS | The operation name in the format "projects/PROJECT/locations/LOCATION/operations/OPERATION\_ID". |
| `gcloud alpha storage insights operations list` | `PARENT_RESOURCE_NAME` | POSITIONAL ARGUMENTS | The operation parent resource in the format ""projects/PROJECT/locations/LOCATION". |
| `gcloud alpha storage insights operations list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha storage insights operations list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha storage insights operations list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha storage insights operations list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha storage insights operations list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `cancel` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID` (the `cancel` example names the project only inside the full resource names of its arguments, so `PROJECT_ID` replaces the project in each of those names, `projects/PROJECT_ID/...`, instead). Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) are written as placeholders (`OPERATION_NAME_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/storage/insights/operations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
