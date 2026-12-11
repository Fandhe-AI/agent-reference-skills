---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/spanner/migrate
---

# gcloud spanner migrate

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha spanner migrate cleanup

Adapted (not in the official docs): in this help text, the `cleanup` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha spanner migrate cleanup - cleanup migration resources given a
        data migration job id

SYNOPSIS
    gcloud alpha spanner migrate cleanup --job-id=JOB_ID
        --target-profile=TARGET_PROFILE [--data-shard-ids=DATA_SHARD_IDS]
        [--dataflow] [--datastream] [--log-level=LOG_LEVEL] [--monitoring]
        [--pub-sub] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To cleanup resources for a data migration job, specify the jobId and the
    boolean flags for the resources that need to be cleaned up. For sharded
    migrations, specific data shard Ids can also be provided.

        For a all shards of a sharded migration, or a non-sharded migration:
        $ gcloud alpha spanner migrate cleanup --job-id="XXX" \
            --target-profile="XXX" --datastream --dataflow --pub-sub \
            --monitoring \
            --project=PROJECT_ID

        For a subset of shards of a sharded migration:
        $ gcloud alpha spanner migrate cleanup --job-id="XXX" \
            --data-shard-ids="lorem,epsum" --target-profile="XXX" \
            --datastream --dataflow --pub-sub --monitoring \
            --project=PROJECT_ID
```

### gcloud alpha spanner migrate data

Adapted (not in the official docs): in this help text, the `data` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha spanner migrate data - migrate data from a source database to
        Cloud Spanner given a schema

SYNOPSIS
    gcloud alpha spanner migrate data --session=SESSION --source=SOURCE
        --target-profile=TARGET_PROFILE [--dataflow-template=DATAFLOW_TEMPLATE]
        [--dry-run] [--log-level=LOG_LEVEL] [--prefix=PREFIX]
        [--project=PROJECT] [--skip-foreign-keys]
        [--source-profile=SOURCE_PROFILE] [--target=TARGET]
        [--write-limit=WRITE_LIMIT] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To copy data to Cloud Spanner given a session file:

        $ gcloud alpha spanner migrate data --session=./session.json \
            --source=postgresql < ~/cart.pg_dump \
            --target-profile='instance=spanner-instance' \
            --project=PROJECT_ID
```

### gcloud alpha spanner migrate schema

Adapted (not in the official docs): in this help text, the `schema` example names the target project with the `PROJECT_ID` placeholder and adds the required `--target-profile` (the official example omits it; the value is the one the `data` example uses); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha spanner migrate schema - migrate schema from a source database
        to Cloud Spanner

SYNOPSIS
    gcloud alpha spanner migrate schema --source=SOURCE
        --target-profile=TARGET_PROFILE [--dry-run] [--log-level=LOG_LEVEL]
        [--prefix=PREFIX] [--project=PROJECT] [--source-profile=SOURCE_PROFILE]
        [--target=TARGET] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To generate schema file from the source database:

        $ gcloud alpha spanner migrate schema --source=postgresql < \
            ~/cart.pg_dump --target-profile='instance=spanner-instance' \
            --project=PROJECT_ID
```

### gcloud alpha spanner migrate schema-and-data

Adapted (not in the official docs): in this help text, the `schema-and-data` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha spanner migrate schema-and-data - migrate data from a source
        database to Cloud Spanner given a schema

SYNOPSIS
    gcloud alpha spanner migrate schema-and-data --source=SOURCE
        --target-profile=TARGET_PROFILE [--dataflow-template=DATAFLOW_TEMPLATE]
        [--dry-run] [--log-level=LOG_LEVEL] [--prefix=PREFIX]
        [--project=PROJECT] [--skip-foreign-keys]
        [--source-profile=SOURCE_PROFILE] [--target=TARGET]
        [--write-limit=WRITE_LIMIT] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To generate schema and copy data to Cloud Spanner from a source database:

        $ gcloud alpha spanner migrate schema-and-data --source=postgresql \
            < ~/cart.pg_dump --target-profile='instance=spanner-instance' \
            --project=PROJECT_ID
```

### gcloud alpha spanner migrate web

Adapted (not in the official docs): in this help text, the `web` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha spanner migrate web - run the web UI assistant for schema
        migrations

SYNOPSIS
    gcloud alpha spanner migrate web [--dataflow-template=DATAFLOW_TEMPLATE]
        [--log-level=LOG_LEVEL] [--open] [--port=PORT] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To run the web UI assistant:

        $ gcloud alpha spanner migrate web \
            --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha spanner migrate cleanup` | `--job-id=JOB_ID` | REQUIRED FLAGS | The job Id of an existing migration job. |
| `gcloud alpha spanner migrate cleanup` | `--target-profile=TARGET_PROFILE` | REQUIRED FLAGS | Flag for specifying connection profile for target database (e.g., "dialect=postgresql)". |
| `gcloud alpha spanner migrate cleanup` | `--data-shard-ids=DATA_SHARD_IDS` | OPTIONAL FLAGS | Relevant to sharded migrations. |
| `gcloud alpha spanner migrate cleanup` | `--dataflow` | OPTIONAL FLAGS | Cleanup dataflow resource(s). |
| `gcloud alpha spanner migrate cleanup` | `--datastream` | OPTIONAL FLAGS | Cleanup datastream resource(s). |
| `gcloud alpha spanner migrate cleanup` | `--log-level=LOG_LEVEL` | OPTIONAL FLAGS | To configure the log level for the execution (INFO, VERBOSE). |
| `gcloud alpha spanner migrate cleanup` | `--monitoring` | OPTIONAL FLAGS | Cleanup monitoring dashboard(s). |
| `gcloud alpha spanner migrate cleanup` | `--pub-sub` | OPTIONAL FLAGS | Cleanup pubsub resource(s). |
| `gcloud alpha spanner migrate data` | `--session=SESSION` | REQUIRED FLAGS | Specifies the file that you restore session state from. |
| `gcloud alpha spanner migrate data` | `--source=SOURCE` | REQUIRED FLAGS | Flag for specifying source database (e.g., PostgreSQL, MySQL, DynamoDB). |
| `gcloud alpha spanner migrate data` | `--target-profile=TARGET_PROFILE` | REQUIRED FLAGS | Flag for specifying connection profile for target database (e.g., "dialect=postgresql)". |
| `gcloud alpha spanner migrate data` | `--dataflow-template=DATAFLOW_TEMPLATE` | OPTIONAL FLAGS | The google cloud storage path of the minimal downtime migration template to use to run the migration job. |
| `gcloud alpha spanner migrate data` | `--dry-run` | OPTIONAL FLAGS | Flag for generating DDL and schema conversion report without creating a Cloud Spanner database. |
| `gcloud alpha spanner migrate data` | `--log-level=LOG_LEVEL` | OPTIONAL FLAGS | To configure the log level for the execution (INFO, VERBOSE). |
| `gcloud alpha spanner migrate data` | `--prefix=PREFIX` | OPTIONAL FLAGS | File prefix for generated files. |
| `gcloud alpha spanner migrate data` | `--project=PROJECT` | OPTIONAL FLAGS | The project in which the migration job and its resources will be created. |
| `gcloud alpha spanner migrate data` | `--skip-foreign-keys` | OPTIONAL FLAGS | Skip creating foreign keys after data migration is complete. |
| `gcloud alpha spanner migrate data` | `--source-profile=SOURCE_PROFILE` | OPTIONAL FLAGS | Flag for specifying connection profile for source database (e.g., "file=\<path\>,format=dump"). |
| `gcloud alpha spanner migrate data` | `--target=TARGET` | OPTIONAL FLAGS | Specifies the target database, defaults to Spanner (accepted values: Spanner) (default "Spanner"). |
| `gcloud alpha spanner migrate data` | `--write-limit=WRITE_LIMIT` | OPTIONAL FLAGS | Number of parallel writers to Cloud Spanner during bulk data migrations (default 40). |
| `gcloud alpha spanner migrate schema` | `--source=SOURCE` | REQUIRED FLAGS | Flag for specifying source database (e.g., PostgreSQL, MySQL, DynamoDB). |
| `gcloud alpha spanner migrate schema` | `--target-profile=TARGET_PROFILE` | REQUIRED FLAGS | Flag for specifying connection profile for target database (e.g., "dialect=postgresql)". |
| `gcloud alpha spanner migrate schema` | `--dry-run` | OPTIONAL FLAGS | Flag for generating DDL and schema conversion report without creating a Cloud Spanner database. |
| `gcloud alpha spanner migrate schema` | `--log-level=LOG_LEVEL` | OPTIONAL FLAGS | To configure the log level for the execution (INFO, VERBOSE). |
| `gcloud alpha spanner migrate schema` | `--prefix=PREFIX` | OPTIONAL FLAGS | File prefix for generated files. |
| `gcloud alpha spanner migrate schema` | `--project=PROJECT` | OPTIONAL FLAGS | The project in which the migration job and its resources will be created. |
| `gcloud alpha spanner migrate schema` | `--source-profile=SOURCE_PROFILE` | OPTIONAL FLAGS | Flag for specifying connection profile for source database (e.g., "file=\<path\>,format=dump"). |
| `gcloud alpha spanner migrate schema` | `--target=TARGET` | OPTIONAL FLAGS | Specifies the target database, defaults to Spanner (accepted values: Spanner) (default "Spanner"). |
| `gcloud alpha spanner migrate schema-and-data` | `--source=SOURCE` | REQUIRED FLAGS | Flag for specifying source database (e.g., PostgreSQL, MySQL, DynamoDB). |
| `gcloud alpha spanner migrate schema-and-data` | `--target-profile=TARGET_PROFILE` | REQUIRED FLAGS | Flag for specifying connection profile for target database (e.g., "dialect=postgresql)". |
| `gcloud alpha spanner migrate schema-and-data` | `--dataflow-template=DATAFLOW_TEMPLATE` | OPTIONAL FLAGS | The google cloud storage path of the minimal downtime migration template to use to run the migration job. |
| `gcloud alpha spanner migrate schema-and-data` | `--dry-run` | OPTIONAL FLAGS | Flag for generating DDL and schema conversion report without creating a Cloud Spanner database. |
| `gcloud alpha spanner migrate schema-and-data` | `--log-level=LOG_LEVEL` | OPTIONAL FLAGS | To configure the log level for the execution (INFO, VERBOSE). |
| `gcloud alpha spanner migrate schema-and-data` | `--prefix=PREFIX` | OPTIONAL FLAGS | File prefix for generated files. |
| `gcloud alpha spanner migrate schema-and-data` | `--project=PROJECT` | OPTIONAL FLAGS | The project in which the migration job and its resources will be created. |
| `gcloud alpha spanner migrate schema-and-data` | `--skip-foreign-keys` | OPTIONAL FLAGS | Skip creating foreign keys after data migration is complete. |
| `gcloud alpha spanner migrate schema-and-data` | `--source-profile=SOURCE_PROFILE` | OPTIONAL FLAGS | Flag for specifying connection profile for source database (e.g., "file=\<path\>,format=dump"). |
| `gcloud alpha spanner migrate schema-and-data` | `--target=TARGET` | OPTIONAL FLAGS | Specifies the target database, defaults to Spanner (accepted values: Spanner) (default "Spanner"). |
| `gcloud alpha spanner migrate schema-and-data` | `--write-limit=WRITE_LIMIT` | OPTIONAL FLAGS | Number of parallel writers to Cloud Spanner during bulk data migrations (default 40). |
| `gcloud alpha spanner migrate web` | `--dataflow-template=DATAFLOW_TEMPLATE` | FLAGS | The google cloud storage path of the minimal downtime migration template to use to run the migration job. |
| `gcloud alpha spanner migrate web` | `--log-level=LOG_LEVEL` | FLAGS | To configure the log level for the execution (INFO, VERBOSE). |
| `gcloud alpha spanner migrate web` | `--open` | FLAGS | Open the Spanner migration tool web interface in the default browser. |
| `gcloud alpha spanner migrate web` | `--port=PORT` | FLAGS | The port in which Spanner migration tool will run, defaults to 8080 |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `cleanup` / `data` / `schema` / `schema-and-data` / `web` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/spanner/migrate (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
