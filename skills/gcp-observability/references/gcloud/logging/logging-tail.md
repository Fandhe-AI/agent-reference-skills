---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/logging/tail
---

# gcloud logging tail

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta logging tail

```text
NAME
    gcloud beta logging tail - tail log entries

SYNOPSIS
    gcloud beta logging tail [LOG_FILTER] [--buffer-window=BUFFER_WINDOW]
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [--bucket=BUCKET --location=LOCATION --view=VIEW]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To stream log entries from Google Compute Engine instances, run:

        $ gcloud beta logging tail "resource.type=gce_instance"

    To stream log entries with severity ERROR or higher, run:

        $ gcloud beta logging tail "severity>=ERROR"

    To stream log entries with severity ERROR but only output the timestamps
    and instance IDs, run:

        $ gcloud beta logging tail "severity>=ERROR" \
            --format="default(timestamp,resource["labels"]["instance_id"])"

    To stream with minimal latency but potentially incorrect ordering:

        $ gcloud beta logging tail "resource.type=gce_instance" \
            --buffer-window=0s

    To stream log entries in your project's syslog log from Compute Engine
    instances containing payloads that include the word SyncAddress and format
    the output in JSON format, run:

        $ gcloud beta logging tail \
            "resource.type=gce_instance AND log_id(syslog) AND \
        textPayload:SyncAddress" --format=json

    To stream log entries from a folder, run:

        $ gcloud beta logging tail "resource.type=global" \
            --folder=[FOLDER_ID]

    Detailed information about filters can be found at:
    https://cloud.google.com/logging/docs/view/logging-query-language
```

### gcloud alpha logging tail

```text
NAME
    gcloud alpha logging tail - tail log entries

SYNOPSIS
    gcloud alpha logging tail [LOG_FILTER] [--buffer-window=BUFFER_WINDOW]
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [--bucket=BUCKET --location=LOCATION --view=VIEW]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta logging tail` | `[LOG_FILTER]` | POSITIONAL ARGUMENTS | Filter expression that specifies the log entries to return. |
| `gcloud beta logging tail` | `--buffer-window=BUFFER_WINDOW` | FLAGS | The duration of time for which entries should be buffered for ordering before being returned. |
| `gcloud beta logging tail` | `--billing-account=BILLING_ACCOUNT_ID` | FLAGS | Billing account of the log entries to tail. |
| `gcloud beta logging tail` | `--folder=FOLDER_ID` | FLAGS | Folder of the log entries to tail. |
| `gcloud beta logging tail` | `--organization=ORGANIZATION_ID` | FLAGS | Organization of the log entries to tail. |
| `gcloud beta logging tail` | `--project=PROJECT_ID` | FLAGS | Project of the log entries to tail. |
| `gcloud beta logging tail` | `--bucket=BUCKET` | FLAGS | Id of the bucket. |
| `gcloud beta logging tail` | `--location=LOCATION` | FLAGS | Location of the bucket. |
| `gcloud beta logging tail` | `--view=VIEW` | FLAGS | Id of the view. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01).
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/logging/tail (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
