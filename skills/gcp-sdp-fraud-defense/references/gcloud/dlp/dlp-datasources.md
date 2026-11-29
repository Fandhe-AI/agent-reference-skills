---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/dlp/datasources
---

# gcloud dlp datasources

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha dlp datasources bigquery analyze

Adapted (not in the official docs): in this help text, the `analyze` example names the target project with the `PROJECT_ID` placeholder; the `bigquery analyze` example passes `myproject.myds.mytable` in single quotes instead of backticks, which a shell would run as a command (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha dlp datasources bigquery analyze - schedule a risk analysis
        job for content in a BigQuery table

SYNOPSIS
    gcloud alpha dlp datasources bigquery analyze INPUT_TABLE
        (--categorical-stat-field=CATEGORICAL_STAT_FIELD
          | --numerical-stat-field=NUMERICAL_STAT_FIELD
          | [--quasi-ids=[QUASI_IDS,...]
          : --sensitive-attribute=SENSITIVE_ATTRIBUTE])
        (--output-table=[OUTPUT_TABLE,...]
          | --output-topics=[OUTPUT_TOPICS,...]) [--job-id=JOB_ID]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a job my-bq-analysis to analyze records in a BigQuery table
    myproject.myds.mytable, run:

        $ gcloud alpha dlp datasources bigquery analyze \
            'myproject.myds.mytable' --job-id my-ds-job \
            --output-topics my-topic --numerical-stat-field col2 \
            --project=PROJECT_ID
```

### gcloud alpha dlp datasources bigquery inspect

Adapted (not in the official docs): in this help text, the `inspect` example names the target project with the `PROJECT_ID` placeholder; the `bigquery inspect` example passes `myproject.myds.mytable` in single quotes instead of backticks, which a shell would run as a command (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha dlp datasources bigquery inspect - schedules a job to inspect
        content in a BigQuery table

SYNOPSIS
    gcloud alpha dlp datasources bigquery inspect INPUT_TABLE
        [--exclude-info-types] [--identifying-fields=[IDENTIFYING_FIELDS,...]]
        [--include-quote] [--info-types=[INFOTYPE,...]] [--job-id=JOB_ID]
        [--max-findings=MAX_FINDINGS]
        [--max-findings-per-item=MAX_FINDINGS_PER_ITEM] [--max-time=MAX_TIME]
        [--min-likelihood=MIN_LIKELIHOOD; default="possible"]
        [--min-time=MIN_TIME]
        [--output-table=OUTPUT_TABLE | --output-topics=[OUTPUT_TOPICS,...]]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command creates a job my-bq-job to scan records in BigQuery
    table myproject.myds.mytable:

        $ gcloud alpha dlp datasources bigquery inspect \
            'myproject.myds.mytable' --job-id my-ds-job \
            --min-time '2018-01-01T12:00:00Z' \
            --max-time '2018-01-31T12:00:00Z' --output-topics my-topic \
            --max-findings-per-item 3 --max-findings 1000 \
            --info-types PHONE_NUMBER,EMAIL_ADDRESS \
            --min-likelihood very-likely --include-quote \
            --exclude-info-types \
            --project=PROJECT_ID
```

### gcloud alpha dlp datasources datastore inspect

Adapted (not in the official docs): in this help text, the `inspect` example names the target project with the `PROJECT_ID` placeholder; the `datastore inspect` example passes `myds:mykind` without the backticks, which a shell would run as a command (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha dlp datasources datastore inspect - schedules a job to inspect
        content in a Cloud Datastore

SYNOPSIS
    gcloud alpha dlp datasources datastore inspect DATASTORE_KIND
        [--exclude-info-types] [--include-quote] [--info-types=[INFOTYPE,...]]
        [--job-id=JOB_ID] [--max-findings=MAX_FINDINGS]
        [--max-findings-per-item=MAX_FINDINGS_PER_ITEM] [--max-time=MAX_TIME]
        [--min-likelihood=MIN_LIKELIHOOD; default="possible"]
        [--min-time=MIN_TIME]
        [--output-table=OUTPUT_TABLE | --output-topics=[OUTPUT_TOPICS,...]]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command creates a job my-ds-job to scan records in Cloud
    Datastore table myds:mykind:

        $ gcloud alpha dlp datasources datastore inspect myds:mykind \
            --job-id my-ds-job --min-time '2018-01-01T12:00:00Z' \
            --max-time '2018-01-31T12:00:00Z' --output-topics my-topic \
            --max-findings-per-item 3 --max-findings 1000 \
            --info-types PHONE_NUMBER,EMAIL_ADDRESS \
            --min-likelihood very-likely --include-quote \
            --exclude-info-types \
            --project=PROJECT_ID
```

### gcloud alpha dlp datasources gcs inspect

Adapted (not in the official docs): in this help text, the `inspect` example names the target project with the `PROJECT_ID` placeholder; the `gcs inspect` example passes `gs://testproject/dlp/*` in single quotes instead of backticks, which a shell would run as a command (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha dlp datasources gcs inspect - schedules a job to inspect
        content in a Google Cloud Storage bucket

SYNOPSIS
    gcloud alpha dlp datasources gcs inspect PATH [--exclude-info-types]
        [--file-size-limit=FILE_SIZE_LIMIT; default=1024] [--include-quote]
        [--info-types=[INFOTYPE,...]] [--job-id=JOB_ID]
        [--max-findings=MAX_FINDINGS]
        [--max-findings-per-item=MAX_FINDINGS_PER_ITEM] [--max-time=MAX_TIME]
        [--min-likelihood=MIN_LIKELIHOOD; default="possible"]
        [--min-time=MIN_TIME]
        [--output-table=OUTPUT_TABLE | --output-topics=[OUTPUT_TOPICS,...]]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command creates a job my-gcs-job to scan files in the Google
    Cloud Storage path gs://testproject/dlp/*:

        $ gcloud alpha dlp datasources gcs inspect \
            'gs://testproject/dlp/*' --job-id my-gcs-job \
            --file-size-limit 10000 --min-time '2018-01-01T12:00:00Z' \
            --max-time '2018-01-31T12:00:00Z' --output-topics my-topic \
            --max-findings-per-item 3 --max-findings 1000 \
            --info-types PHONE_NUMBER,EMAIL_ADDRESS \
            --min-likelihood very-likely --include-quote \
            --exclude-info-types \
            --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha dlp datasources bigquery analyze` | `INPUT_TABLE` | POSITIONAL ARGUMENTS | BigQuery table to scan. |
| `gcloud alpha dlp datasources bigquery analyze` | `--categorical-stat-field=CATEGORICAL_STAT_FIELD` | REQUIRED FLAGS | An individual column to compute numerical stats on, including number of distinct values and value count distribution. |
| `gcloud alpha dlp datasources bigquery analyze` | `--numerical-stat-field=NUMERICAL_STAT_FIELD` | REQUIRED FLAGS | Individual column to compute numerical stats on. |
| `gcloud alpha dlp datasources bigquery analyze` | `--quasi-ids=[QUASI_IDS,...]` | REQUIRED FLAGS | A set of quasi-identifiers indicating how equivalence classes are defined for the l-diversity computation. |
| `gcloud alpha dlp datasources bigquery analyze` | `--sensitive-attribute=SENSITIVE_ATTRIBUTE` | REQUIRED FLAGS | Sensitive field for computing the l-diversity value. |
| `gcloud alpha dlp datasources bigquery analyze` | `--output-table=[OUTPUT_TABLE,...]` | REQUIRED FLAGS | Publishes results of a Cloud DLP job to a BigQuery table. |
| `gcloud alpha dlp datasources bigquery analyze` | `--output-topics=[OUTPUT_TOPICS,...]` | REQUIRED FLAGS | Publishes the results of a Cloud DLP job to one or more Cloud Pub/Sub topics. |
| `gcloud alpha dlp datasources bigquery analyze` | `--job-id=JOB_ID` | OPTIONAL FLAGS | Optional job ID to use for the created job. |
| `gcloud alpha dlp datasources bigquery inspect` | `INPUT_TABLE` | POSITIONAL ARGUMENTS | BigQuery table to scan. |
| `gcloud alpha dlp datasources bigquery inspect` | `--exclude-info-types` | FLAGS | Whether or not to exclude type information of the findings. |
| `gcloud alpha dlp datasources bigquery inspect` | `--identifying-fields=[IDENTIFYING_FIELDS,...]` | FLAGS | Comma separated list of references to field names uniquely identifying rows within the BigQuery table. |
| `gcloud alpha dlp datasources bigquery inspect` | `--include-quote` | FLAGS | If True, a contextual quote from the data that triggered a finding is included in the response. |
| `gcloud alpha dlp datasources bigquery inspect` | `--info-types=[INFOTYPE,...]` | FLAGS | Which infoTypes to scan input for. |
| `gcloud alpha dlp datasources bigquery inspect` | `--job-id=JOB_ID` | FLAGS | Optional job ID to use for the created job. |
| `gcloud alpha dlp datasources bigquery inspect` | `--max-findings=MAX_FINDINGS` | FLAGS | Maximum number of findings that will be returned per execution. |
| `gcloud alpha dlp datasources bigquery inspect` | `--max-findings-per-item=MAX_FINDINGS_PER_ITEM` | FLAGS | Maximum number of findings that will be returned for each item scanned. |
| `gcloud alpha dlp datasources bigquery inspect` | `--max-time=MAX_TIME` | FLAGS | Scan will include items in repository whose age is \>= min-time and \<= max-time. |
| `gcloud alpha dlp datasources bigquery inspect` | `--min-likelihood=MIN_LIKELIHOOD` | FLAGS | Only return findings equal to or above this threshold. Default: "possible". |
| `gcloud alpha dlp datasources bigquery inspect` | `--min-time=MIN_TIME` | FLAGS | Scan will include items in repository whose age is \>= min-time and \<= max-time. |
| `gcloud alpha dlp datasources bigquery inspect` | `--output-table=OUTPUT_TABLE` | FLAGS | Publishes results of a Cloud DLP job a BigQuery table. |
| `gcloud alpha dlp datasources bigquery inspect` | `--output-topics=[OUTPUT_TOPICS,...]` | FLAGS | Publishes the results of a Cloud DLP job to one or more Cloud Pub/Sub topics. |
| `gcloud alpha dlp datasources datastore inspect` | `DATASTORE_KIND` | POSITIONAL ARGUMENTS | The Cloud Datastore kind or table to scan. |
| `gcloud alpha dlp datasources datastore inspect` | `--exclude-info-types` | FLAGS | Whether or not to exclude type information of the findings. |
| `gcloud alpha dlp datasources datastore inspect` | `--include-quote` | FLAGS | If True, a contextual quote from the data that triggered a finding is included in the response. |
| `gcloud alpha dlp datasources datastore inspect` | `--info-types=[INFOTYPE,...]` | FLAGS | Which infoTypes to scan input for. |
| `gcloud alpha dlp datasources datastore inspect` | `--job-id=JOB_ID` | FLAGS | Optional job ID to use for the created job. |
| `gcloud alpha dlp datasources datastore inspect` | `--max-findings=MAX_FINDINGS` | FLAGS | Maximum number of findings that will be returned per execution. |
| `gcloud alpha dlp datasources datastore inspect` | `--max-findings-per-item=MAX_FINDINGS_PER_ITEM` | FLAGS | Maximum number of findings that will be returned for each item scanned. |
| `gcloud alpha dlp datasources datastore inspect` | `--max-time=MAX_TIME` | FLAGS | Scan will include items in repository whose age is \>= min-time and \<= max-time. |
| `gcloud alpha dlp datasources datastore inspect` | `--min-likelihood=MIN_LIKELIHOOD` | FLAGS | Only return findings equal to or above this threshold. Default: "possible". |
| `gcloud alpha dlp datasources datastore inspect` | `--min-time=MIN_TIME` | FLAGS | Scan will include items in repository whose age is \>= min-time and \<= max-time. |
| `gcloud alpha dlp datasources datastore inspect` | `--output-table=OUTPUT_TABLE` | FLAGS | Publishes results of a Cloud DLP job a BigQuery table. |
| `gcloud alpha dlp datasources datastore inspect` | `--output-topics=[OUTPUT_TOPICS,...]` | FLAGS | Publishes the results of a Cloud DLP job to one or more Cloud Pub/Sub topics. |
| `gcloud alpha dlp datasources gcs inspect` | `PATH` | POSITIONAL ARGUMENTS | Google Cloud Storage URL to scan for files with optional wildcard character (\*) -- for example, gs://my-bucket/\*. |
| `gcloud alpha dlp datasources gcs inspect` | `--exclude-info-types` | FLAGS | Whether or not to exclude type information of the findings. |
| `gcloud alpha dlp datasources gcs inspect` | `--file-size-limit=FILE_SIZE_LIMIT` | FLAGS | Integer indicating max number of bytes to scan from a file. Default: 1024. |
| `gcloud alpha dlp datasources gcs inspect` | `--include-quote` | FLAGS | If True, a contextual quote from the data that triggered a finding is included in the response. |
| `gcloud alpha dlp datasources gcs inspect` | `--info-types=[INFOTYPE,...]` | FLAGS | Which infoTypes to scan input for. |
| `gcloud alpha dlp datasources gcs inspect` | `--job-id=JOB_ID` | FLAGS | Optional job ID to use for the created job. |
| `gcloud alpha dlp datasources gcs inspect` | `--max-findings=MAX_FINDINGS` | FLAGS | Maximum number of findings that will be returned per execution. |
| `gcloud alpha dlp datasources gcs inspect` | `--max-findings-per-item=MAX_FINDINGS_PER_ITEM` | FLAGS | Maximum number of findings that will be returned for each item scanned. |
| `gcloud alpha dlp datasources gcs inspect` | `--max-time=MAX_TIME` | FLAGS | Scan will include items in repository whose age is \>= min-time and \<= max-time. |
| `gcloud alpha dlp datasources gcs inspect` | `--min-likelihood=MIN_LIKELIHOOD` | FLAGS | Only return findings equal to or above this threshold. Default: "possible". |
| `gcloud alpha dlp datasources gcs inspect` | `--min-time=MIN_TIME` | FLAGS | Scan will include items in repository whose age is \>= min-time and \<= max-time. |
| `gcloud alpha dlp datasources gcs inspect` | `--output-table=OUTPUT_TABLE` | FLAGS | Publishes results of a Cloud DLP job a BigQuery table. |
| `gcloud alpha dlp datasources gcs inspect` | `--output-topics=[OUTPUT_TOPICS,...]` | FLAGS | Publishes the results of a Cloud DLP job to one or more Cloud Pub/Sub topics. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `analyze` / `inspect` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs: the examples of `gcloud alpha dlp datasources bigquery analyze`, `gcloud alpha dlp datasources bigquery inspect` and `gcloud alpha dlp datasources gcs inspect` in `gcloud help` write the positional argument (`INPUT_TABLE`, `PATH`) with backticks: `` `myproject.myds.mytable` `` and `` `gs://testproject/dlp/*` ``. A shell runs the backticked text as a command substitution (`/bin/bash` reports "myproject.myds.mytable: command not found" and "gs://testproject/dlp/*: No such file or directory" and the substitution yields no argument), so the table or path does not reach gcloud. This page writes them in single quotes, `'myproject.myds.mytable'` and `'gs://testproject/dlp/*'`, which also keep the shell from expanding the `*` (Adapted).
- Corrected from the official docs: the example of `gcloud alpha dlp datasources datastore inspect` in `gcloud help` writes the positional `DATASTORE_KIND` as `` `myds:mykind` `` with backticks; a shell runs the backticked text as a command substitution (`/bin/bash` reports "myds:mykind: command not found" and passes no argument), so the kind does not reach gcloud. This page writes `myds:mykind` without the backticks (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/dlp/datasources (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
