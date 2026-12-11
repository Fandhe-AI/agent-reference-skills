---
source: https://docs.cloud.google.com/sdk/gcloud/reference/spanner/databases/execute-sql
---

# gcloud spanner databases execute-sql

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud spanner databases execute-sql

Adapted (not in the official docs): in this help text, the `execute-sql` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud spanner databases execute-sql - executes a SQL query against a Cloud
        Spanner database

SYNOPSIS
    gcloud spanner databases execute-sql (DATABASE : --instance=INSTANCE)
        --sql=SQL [--database-role=DATABASE_ROLE] [--enable-partitioned-dml]
        [--priority=PRIORITY] [--query-mode=QUERY_MODE; default="NORMAL"]
        [--timeout=TIMEOUT; default="10m"]
        [--read-timestamp=TIMESTAMP | --strong] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Executes a SQL query against a Cloud Spanner database.

EXAMPLES
    To execute a SQL SELECT statement against example-database under
    example-instance, run:

        $ gcloud spanner databases execute-sql example-database \
            --instance=example-instance \
            --sql='SELECT * FROM MyTable WHERE MyKey = 1' \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Database resource - The Cloud Spanner database to execute the SQL query
     against. The arguments in this group can be used to specify the attributes
     of this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument database on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DATABASE
          ID of the database or fully qualified identifier for the database.

          To set the database attribute:
          + provide the argument database on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --instance=INSTANCE
          The Cloud Spanner instance for the database.

          To set the instance attribute:
          + provide the argument database on the command line with a fully
            specified name;
          + provide the argument --instance on the command line;
          + set the property spanner/instance.

REQUIRED FLAGS
     --sql=SQL
        The SQL query to issue to the database. Cloud Spanner SQL is described
        at https://cloud.google.com/spanner/docs/query-syntax

OPTIONAL FLAGS
     --database-role=DATABASE_ROLE
        Database role user assumes while accessing the database.

     --enable-partitioned-dml
        Execute DML statement using Partitioned DML

     --priority=PRIORITY
        The priority for the execute SQL request. PRIORITY must be one of:
        high, low, medium, unspecified.

     --query-mode=QUERY_MODE; default="NORMAL"
        Mode in which the query must be processed. QUERY_MODE must be one of:

         NORMAL
            Returns only the query result, without any information about the
            query plan.
         PLAN
            Returns only the query plan, without any result rows or execution
            statistics information.
         PROFILE
            Returns the query plan, overall execution statistics,
            operator-level execution statistics, along with the result rows.
         WITH_PLAN_AND_STATS
            Returns the query plan, overall (but not operator-level) execution
            statistics, along with the results.
         WITH_STATS
            Returns the overall (but not operator-level) execution statistics
            along with the results.

     --timeout=TIMEOUT; default="10m"
        Maximum time to wait for the SQL query to complete. See $ gcloud topic
        datetimes for information on duration formats.

     Read-only query timestamp bound. The default is --strong. See
     https://cloud.google.com/spanner/docs/timestamp-bounds.

     At most one of these can be specified:

       --read-timestamp=TIMESTAMP
          Perform a query at the given timestamp.

       --strong
          Perform a strong query.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha spanner databases execute-sql

        $ gcloud beta spanner databases execute-sql
```

### gcloud beta spanner databases execute-sql

```text
NAME
    gcloud beta spanner databases execute-sql - executes a SQL query against a
        Cloud Spanner database

SYNOPSIS
    gcloud beta spanner databases execute-sql (DATABASE : --instance=INSTANCE)
        --sql=SQL [--database-role=DATABASE_ROLE] [--enable-partitioned-dml]
        [--priority=PRIORITY] [--query-mode=QUERY_MODE; default="NORMAL"]
        [--timeout=TIMEOUT; default="10m"]
        [--read-timestamp=TIMESTAMP | --strong] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha spanner databases execute-sql

```text
NAME
    gcloud alpha spanner databases execute-sql - executes a SQL query against a
        Cloud Spanner database

SYNOPSIS
    gcloud alpha spanner databases execute-sql (DATABASE : --instance=INSTANCE)
        --sql=SQL [--database-role=DATABASE_ROLE] [--enable-partitioned-dml]
        [--priority=PRIORITY] [--query-mode=QUERY_MODE; default="NORMAL"]
        [--timeout=TIMEOUT; default="10m"]
        [--read-timestamp=TIMESTAMP | --strong] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud spanner databases execute-sql` | `DATABASE` | POSITIONAL ARGUMENTS | ID of the database or fully qualified identifier for the database. |
| `gcloud spanner databases execute-sql` | `--instance=INSTANCE` | POSITIONAL ARGUMENTS | The Cloud Spanner instance for the database. |
| `gcloud spanner databases execute-sql` | `--sql=SQL` | REQUIRED FLAGS | The SQL query to issue to the database. |
| `gcloud spanner databases execute-sql` | `--database-role=DATABASE_ROLE` | OPTIONAL FLAGS | Database role user assumes while accessing the database. |
| `gcloud spanner databases execute-sql` | `--enable-partitioned-dml` | OPTIONAL FLAGS | Execute DML statement using Partitioned DML |
| `gcloud spanner databases execute-sql` | `--priority=PRIORITY` | OPTIONAL FLAGS | The priority for the execute SQL request. |
| `gcloud spanner databases execute-sql` | `--query-mode=QUERY_MODE` | OPTIONAL FLAGS | Mode in which the query must be processed. Default: "NORMAL". |
| `gcloud spanner databases execute-sql` | `--timeout=TIMEOUT` | OPTIONAL FLAGS | Maximum time to wait for the SQL query to complete. Default: "10m". |
| `gcloud spanner databases execute-sql` | `--read-timestamp=TIMESTAMP` | OPTIONAL FLAGS | Perform a query at the given timestamp. |
| `gcloud spanner databases execute-sql` | `--strong` | OPTIONAL FLAGS | Perform a strong query. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `execute-sql` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/spanner/databases/execute-sql (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
