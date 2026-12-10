---
source: https://docs.cloud.google.com/sdk/gcloud/reference/logging/copy
---

# gcloud logging copy

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud logging copy

Adapted (not in the official docs): in this help text, the `copy` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud logging copy - copy log entries

SYNOPSIS
    gcloud logging copy BUCKET_ID DESTINATION --location=LOCATION
        [--log-filter=LOG_FILTER]
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud logging copy starts the process to copy log entries from a log
    bucket to a destination.

EXAMPLES
    To start a copy log entries operation, run:

        $ gcloud logging copy BUCKET_ID DESTINATION --location=LOCATION \
            --project=PROJECT_ID

    To copy log entries in a specific time window, run:

        $ gcloud logging copy BUCKET_ID DESTINATION --location=LOCATION \
            --log-filter='timestamp<="2021-05-31T23:59:59Z" AND
         timestamp>="2021-05-31T00:00:00Z"' \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     BUCKET_ID
        Id of the log bucket to copy logs from. Example: my-bucket

     DESTINATION
        Destination to copy logs to. Example: Cloud Storage bucket:
        storage.googleapis.com/my-cloud-storage-bucket

REQUIRED FLAGS
     --location=LOCATION
        Location of the log bucket.

OPTIONAL FLAGS
     --log-filter=LOG_FILTER
        A filter specifying which log entries to copy. The filter must be no
        more than 20k characters. An empty filter matches all log entries.

     At most one of these can be specified:

       --billing-account=BILLING_ACCOUNT_ID
          Billing account of the log entries to copy.

       --folder=FOLDER_ID
          Folder of the log entries to copy.

       --organization=ORGANIZATION_ID
          Organization of the log entries to copy.

       --project=PROJECT_ID
          Project of the log entries to copy.

          The Google Cloud project ID to use for this invocation. If omitted,
          then the current project is assumed; the current project can be
          listed using gcloud config list --format='text(core.project)' and can
          be set using gcloud config set project PROJECTID.

          --project and its fallback core/project property play two roles in
          the invocation: they specify both the project of the resource to
          operate on, and the project for API enablement checks, quota, and
          billing. To specify a different project for quota and billing, use
          the --billing-project flag or the billing/quota_project property.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha logging copy

        $ gcloud beta logging copy
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud logging copy BUCKET_ID DESTINATION \
    --location=LOCATION \
    --log-filter='timestamp<="2021-05-31T23:59:59Z" AND timestamp>="2021-05-31T00:00:00Z"' \
    --project=PROJECT_ID
```

### gcloud beta logging copy

```text
NAME
    gcloud beta logging copy - copy log entries

SYNOPSIS
    gcloud beta logging copy BUCKET_ID DESTINATION --location=LOCATION
        [--log-filter=LOG_FILTER]
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha logging copy

```text
NAME
    gcloud alpha logging copy - copy log entries

SYNOPSIS
    gcloud alpha logging copy BUCKET_ID DESTINATION --location=LOCATION
        [--log-filter=LOG_FILTER]
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud logging copy` | `BUCKET_ID` | POSITIONAL ARGUMENTS | Id of the log bucket to copy logs from. |
| `gcloud logging copy` | `DESTINATION` | POSITIONAL ARGUMENTS | Destination to copy logs to. |
| `gcloud logging copy` | `--location=LOCATION` | REQUIRED FLAGS | Location of the log bucket. |
| `gcloud logging copy` | `--log-filter=LOG_FILTER` | OPTIONAL FLAGS | A filter specifying which log entries to copy. |
| `gcloud logging copy` | `--billing-account=BILLING_ACCOUNT_ID` | OPTIONAL FLAGS | Billing account of the log entries to copy. |
| `gcloud logging copy` | `--folder=FOLDER_ID` | OPTIONAL FLAGS | Folder of the log entries to copy. |
| `gcloud logging copy` | `--organization=ORGANIZATION_ID` | OPTIONAL FLAGS | Organization of the log entries to copy. |
| `gcloud logging copy` | `--project=PROJECT_ID` | OPTIONAL FLAGS | Project of the log entries to copy. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `copy` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/logging/copy (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
