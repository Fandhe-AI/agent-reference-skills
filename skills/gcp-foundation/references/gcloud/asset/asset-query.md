---
source: https://docs.cloud.google.com/sdk/gcloud/reference/asset/query
---

# gcloud asset query

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud asset query

```text
NAME
    gcloud asset query - query the Cloud assets

SYNOPSIS
    gcloud asset query
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID)
        (--job-reference=JOB_REFERENCE | --statement=STATEMENT)
        [--page-size=PAGE_SIZE] [--page-token=PAGE_TOKEN] [--timeout=TIMEOUT]
        [--snapshot-time=SNAPSHOT_TIME
          | [--start-time=START_TIME : --end-time=END_TIME]]
        [--write-disposition=WRITE_DISPOSITION [--bigquery-table=BIGQUERY_TABLE
          : --bigquery-dataset=BIGQUERY_DATASET]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Issue an analytical query on Cloud assets using a BigQuery Standard SQL
    compatible statement.

EXAMPLES
    To count the number of compute instances, run:

        $ gcloud asset query --project='test-project' \
            --statement='SELECT * FROM compute_googleapis_com_Instance'

    To see the query result of the previous job, pass the job-reference from
    the previous response:

        $ gcloud asset query --project='test-project' \
            --job-reference=<job-reference-from>

REQUIRED FLAGS
     Exactly one of these must be specified:

       --folder=FOLDER_ID
          The ID of the folder which is the root asset.

       --organization=ORGANIZATION_ID
          The ID of the organization which is the root asset.

       --project=PROJECT_ID
          The project which is the root asset.

          The Google Cloud project ID to use for this invocation. If omitted,
          then the current project is assumed; the current project can be
          listed using gcloud config list --format='text(core.project)' and can
          be set using gcloud config set project PROJECTID.

          --project and its fallback core/project property play two roles in
          the invocation: they specify both the project of the resource to
          operate on, and the project for API enablement checks, quota, and
          billing. To specify a different project for quota and billing, use
          the --billing-project flag or the billing/quota_project property.

     The query or job reference of the query request.

     Exactly one of these must be specified:

       --job-reference=JOB_REFERENCE
          Reference to the query job, which is from the previous call.

       --statement=STATEMENT
          A BigQuery Standard SQL compatible statement. If the query execution
          finishes within timeout and there is no pagination, the full query
          results will be returned. Otherwise, pass job_reference from previous
          call as --job-reference to obtain the full results.

OPTIONAL FLAGS
     --page-size=PAGE_SIZE
        The maximum number of rows to return in the results. One page is also
        limited to 10 MB.

     --page-token=PAGE_TOKEN
        A page token received from previous call.

     --timeout=TIMEOUT
        Maximum amount of time that the client will wait for the query to
        complete.

     Specifies what time period or point in time to query asset metadata at.

     At most one of these can be specified:

       --snapshot-time=SNAPSHOT_TIME
          Timestamp to take a snapshot on assets. This can only be a current or
          past time. If not specified, the current time will be used. Due to
          delays in resource data collection and indexing, there is a volatile
          window during which running the same query at different times may
          return different results. See $ gcloud topic datetimes for
          information on time formats.

       Or at least one of these can be specified:

         Specifies what time period or point in time to query asset metadata
         at.

         --start-time=START_TIME
            Start time of the time window (inclusive) for the asset history.
            Must be after the current time minus 35 days. See $ gcloud topic
            datetimes for information on time formats.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --end-time=END_TIME
            End time of the time window (exclusive) for the asset history.
            Defaults to current time if not specified. See $ gcloud topic
            datetimes for information on time formats.

     The BigQuery destination for query system.

     --write-disposition=WRITE_DISPOSITION
        Specifies the action that occurs if the destination table or partition
        already exists. WRITE_DISPOSITION must be one of:

         write-append
            If the table or partition already exists, BigQuery appends the data
            to the table or the latest partition.
         write-empty
            If the table already exists and contains data, an error is
            returned.
         write-truncate
            If the table or partition already exists, BigQuery overwrites the
            entire table or all the partition's data.

     Table resource - The bigquery-table for the export. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument --bigquery-table on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --bigquery-table=BIGQUERY_TABLE
        ID of the table or fully qualified identifier for the table.

        To set the table attribute:
        * provide the argument --bigquery-table on the command line.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --bigquery-dataset=BIGQUERY_DATASET
        The id of the BigQuery dataset.

        To set the bigquery-dataset attribute:
        * provide the argument --bigquery-table on the command line with a
          fully specified name;
        * provide the argument --bigquery-dataset on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha asset query

        $ gcloud beta asset query
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud asset query \
    --project='test-project' \
    --job-reference=JOB_REFERENCE_FROM
```

### gcloud beta asset query

```text
NAME
    gcloud beta asset query - query the Cloud assets

SYNOPSIS
    gcloud beta asset query
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID)
        (--job-reference=JOB_REFERENCE | --statement=STATEMENT)
        [--page-size=PAGE_SIZE] [--page-token=PAGE_TOKEN] [--timeout=TIMEOUT]
        [--snapshot-time=SNAPSHOT_TIME
          | [--start-time=START_TIME : --end-time=END_TIME]]
        [--write-disposition=WRITE_DISPOSITION [--bigquery-table=BIGQUERY_TABLE
          : --bigquery-dataset=BIGQUERY_DATASET]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha asset query

```text
NAME
    gcloud alpha asset query - query the Cloud assets

SYNOPSIS
    gcloud alpha asset query
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID)
        (--job-reference=JOB_REFERENCE | --statement=STATEMENT)
        [--page-size=PAGE_SIZE] [--page-token=PAGE_TOKEN] [--timeout=TIMEOUT]
        [--snapshot-time=SNAPSHOT_TIME
          | [--start-time=START_TIME : --end-time=END_TIME]]
        [--write-disposition=WRITE_DISPOSITION [--bigquery-table=BIGQUERY_TABLE
          : --bigquery-dataset=BIGQUERY_DATASET]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud asset query` | `--folder=FOLDER_ID` | REQUIRED FLAGS | The ID of the folder which is the root asset. |
| `gcloud asset query` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | The ID of the organization which is the root asset. |
| `gcloud asset query` | `--project=PROJECT_ID` | REQUIRED FLAGS | The project which is the root asset. |
| `gcloud asset query` | `--job-reference=JOB_REFERENCE` | REQUIRED FLAGS | Reference to the query job, which is from the previous call. |
| `gcloud asset query` | `--statement=STATEMENT` | REQUIRED FLAGS | A BigQuery Standard SQL compatible statement. |
| `gcloud asset query` | `--page-size=PAGE_SIZE` | OPTIONAL FLAGS | The maximum number of rows to return in the results. |
| `gcloud asset query` | `--page-token=PAGE_TOKEN` | OPTIONAL FLAGS | A page token received from previous call. |
| `gcloud asset query` | `--timeout=TIMEOUT` | OPTIONAL FLAGS | Maximum amount of time that the client will wait for the query to complete. |
| `gcloud asset query` | `--snapshot-time=SNAPSHOT_TIME` | OPTIONAL FLAGS | Timestamp to take a snapshot on assets. |
| `gcloud asset query` | `--start-time=START_TIME` | OPTIONAL FLAGS | Start time of the time window (inclusive) for the asset history. |
| `gcloud asset query` | `--end-time=END_TIME` | OPTIONAL FLAGS | End time of the time window (exclusive) for the asset history. |
| `gcloud asset query` | `--write-disposition=WRITE_DISPOSITION` | OPTIONAL FLAGS | Specifies the action that occurs if the destination table or partition already exists. |
| `gcloud asset query` | `--bigquery-table=BIGQUERY_TABLE` | OPTIONAL FLAGS | ID of the table or fully qualified identifier for the table. |
| `gcloud asset query` | `--bigquery-dataset=BIGQUERY_DATASET` | OPTIONAL FLAGS | The id of the BigQuery dataset. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above is verbatim): angle-bracket placeholders such as `<service-name>` are shell redirections when pasted into bash; the runnable form writes them as upper-case placeholders (`SERVICE_NAME`).
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/asset/query (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
