---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/dlp/job-triggers
---

# gcloud dlp job-triggers

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha dlp job-triggers create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha dlp job-triggers create - creates a Cloud DLP job trigger

SYNOPSIS
    gcloud alpha dlp job-triggers create JOB_TRIGGER
        --trigger-schedule=TRIGGER_SCHEDULE
        (--datastore-kind=DATASTORE_KIND | --input-table=INPUT_TABLE
          | --path=PATH)
        (--output-table=[OUTPUT_TABLE,...]
          | --output-topics=[OUTPUT_TOPICS,...]) [--description=DESCRIPTION]
        [--display-name=DISPLAY_NAME] [--exclude-info-types] [--include-quote]
        [--info-types=[INFOTYPE,...]] [--max-findings=MAX_FINDINGS]
        [--max-findings-per-item=MAX_FINDINGS_PER_ITEM]
        [--min-likelihood=MIN_LIKELIHOOD; default="possible"]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command creates a job trigger named my_job_trigger:

        $ gcloud alpha dlp job-triggers create my_job_trigger \
            --display-name Daily_Inspect_Trigger \
            --description 'My New Trigger' \
            --input-table myproject.mydataset.input \
            --output-topics my-topic --max-findings-per-item 3 \
            --max-findings 1000 \
            --info-types PHONE_NUMBER,US_DRIVERS_LICENSE \
            --min-likelihood very-likely --include-quote \
            --exclude-info-types --trigger-schedule 8400s \
            --project=PROJECT_ID
```

### gcloud alpha dlp job-triggers delete

```text
NAME
    gcloud alpha dlp job-triggers delete - delete a Cloud DLP job trigger

SYNOPSIS
    gcloud alpha dlp job-triggers delete JOB_TRIGGER [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud alpha dlp job-triggers delete JOB_TRIGGER_ID \
    --project=PROJECT_ID
```

### gcloud alpha dlp job-triggers describe

```text
NAME
    gcloud alpha dlp job-triggers describe - get the latest status of a Cloud
        DLP job trigger

SYNOPSIS
    gcloud alpha dlp job-triggers describe JOB_TRIGGER [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud alpha dlp job-triggers describe JOB_TRIGGER_ID \
    --project=PROJECT_ID
```

### gcloud alpha dlp job-triggers list

```text
NAME
    gcloud alpha dlp job-triggers list - list Cloud DLP job triggers

SYNOPSIS
    gcloud alpha dlp job-triggers list [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud alpha dlp job-triggers list \
    --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha dlp job-triggers create` | `JOB_TRIGGER` | POSITIONAL ARGUMENTS | ID of the job\_trigger or fully qualified identifier for the job\_trigger. |
| `gcloud alpha dlp job-triggers create` | `--trigger-schedule=TRIGGER_SCHEDULE` | REQUIRED FLAGS | Duration specifying how often the triggered job will be run. |
| `gcloud alpha dlp job-triggers create` | `--datastore-kind=DATASTORE_KIND` | REQUIRED FLAGS | The Cloud Datastore kind or table to scan. |
| `gcloud alpha dlp job-triggers create` | `--input-table=INPUT_TABLE` | REQUIRED FLAGS | BigQuery table to scan. |
| `gcloud alpha dlp job-triggers create` | `--path=PATH` | REQUIRED FLAGS | Google Cloud Storage URL to scan for files with optional wildcard character (\*) -- for example, gs://my-bucket/\*. |
| `gcloud alpha dlp job-triggers create` | `--output-table=[OUTPUT_TABLE,...]` | REQUIRED FLAGS | Publishes results of a Cloud DLP job a BigQuery table. |
| `gcloud alpha dlp job-triggers create` | `--output-topics=[OUTPUT_TOPICS,...]` | REQUIRED FLAGS | Publishes the results of a Cloud DLP job to one or more Cloud Pub/Sub topics. |
| `gcloud alpha dlp job-triggers create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | User provided description (maximum 256 characters) |
| `gcloud alpha dlp job-triggers create` | `--display-name=DISPLAY_NAME` | OPTIONAL FLAGS | Display name of the job trigger (maximum 100 characters) |
| `gcloud alpha dlp job-triggers create` | `--exclude-info-types` | OPTIONAL FLAGS | Whether or not to exclude type information of the findings. |
| `gcloud alpha dlp job-triggers create` | `--include-quote` | OPTIONAL FLAGS | If True, a contextual quote from the data that triggered a finding is included in the response. |
| `gcloud alpha dlp job-triggers create` | `--info-types=[INFOTYPE,...]` | OPTIONAL FLAGS | Which infoTypes to scan input for. |
| `gcloud alpha dlp job-triggers create` | `--max-findings=MAX_FINDINGS` | OPTIONAL FLAGS | Maximum number of findings that will be returned per execution. |
| `gcloud alpha dlp job-triggers create` | `--max-findings-per-item=MAX_FINDINGS_PER_ITEM` | OPTIONAL FLAGS | Maximum number of findings that will be returned for each item scanned. |
| `gcloud alpha dlp job-triggers create` | `--min-likelihood=MIN_LIKELIHOOD` | OPTIONAL FLAGS | Only return findings equal to or above this threshold. Default: "possible". |
| `gcloud alpha dlp job-triggers delete` | `JOB_TRIGGER` | POSITIONAL ARGUMENTS | ID of the job\_trigger or fully qualified identifier for the job\_trigger. |
| `gcloud alpha dlp job-triggers describe` | `JOB_TRIGGER` | POSITIONAL ARGUMENTS | ID of the job\_trigger or fully qualified identifier for the job\_trigger. |
| `gcloud alpha dlp job-triggers list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha dlp job-triggers list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha dlp job-triggers list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha dlp job-triggers list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha dlp job-triggers list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud alpha dlp job-triggers delete` / `gcloud alpha dlp job-triggers describe` / `gcloud alpha dlp job-triggers list` have no EXAMPLES in any release track on this page; this page adds a minimal example after each help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out. Before running `gcloud alpha dlp job-triggers delete`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/dlp/job-triggers (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
