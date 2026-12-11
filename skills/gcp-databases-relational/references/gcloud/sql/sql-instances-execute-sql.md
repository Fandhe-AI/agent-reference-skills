---
source: https://docs.cloud.google.com/sdk/gcloud/reference/sql/instances/execute-sql
---

# gcloud sql instances execute-sql

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud sql instances execute-sql

Adapted (not in the official docs): in this help text, the `execute-sql` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_ID`, `SECRET_ID`); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud sql instances execute-sql - executes a statement on a Cloud SQL
        instance

SYNOPSIS
    gcloud sql instances execute-sql INSTANCE --sql=SQL
        [--database=DATABASE, -d DATABASE]
        [--partial-result-mode=PARTIAL_RESULT_MODE]
        [--password-secret-version=PASSWORD_SECRET_VERSION]
        [--row-limit=ROW_LIMIT] [--user=USER] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Executes a statement on a Cloud SQL instance. Before executing statements,
    follow Cloud SQL Data API's instructions to configure your database user
    and permissions. Note: The requests and responses might transit through
    intermediate locations between your client and the location of the target
    instance.

EXAMPLES
    To execute a statement on a Cloud SQL instance using IAM database
    authentication, run:

        $ gcloud sql instances execute-sql INSTANCE_ID \
            --sql="ALTER TABLE employees RENAME TO personnel;" \
            --database=my-db \
            --project=PROJECT_ID

    To execute a statement on a Cloud SQL instance using password
    authentication, run:

        $ gcloud sql instances execute-sql INSTANCE_ID \
            --sql="ALTER TABLE employees RENAME TO personnel;" \
            --database=my-db --user=my-user \
            --password-secret-version=projects/PROJECT_ID/locations/secret-location/secrets/SECRET_ID/versions/latest \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     INSTANCE
        Cloud SQL instance ID.

REQUIRED FLAGS
     --sql=SQL
        SQL statement(s) to execute. It supports multiple statements as well.
        When it starts with the character '@', the rest should be a filepath to
        read the SQL statement(s) from. For example, --sql=@my_script.sql.

OPTIONAL FLAGS
     --database=DATABASE, -d DATABASE
        Database on which the statement is executed.

     --partial-result-mode=PARTIAL_RESULT_MODE
        Controls how the API responds when the SQL execution result is
        incomplete due to size limit or other reasons. The default mode is to
        return an error instead of returning a partial result.
        PARTIAL_RESULT_MODE must be one of:

         ALLOW_PARTIAL_RESULT
            If the complete result is unavailable, returns a partial result,
            marks the field <code>partial_result</code> to <code>true</code>,
            and doesn't throw an error.
         FAIL_PARTIAL_RESULT
            If the complete result is unavailable, returns an error and doesn't
            return the partial result.
         PARTIAL_RESULT_MODE_UNSPECIFIED
            Unspecified mode, effectively the same as
            <code>FAIL_PARTIAL_RESULT</code>.

     --password-secret-version=PASSWORD_SECRET_VERSION
        The resource name of the Secret Manager secret holding the password for
        the database user. The secret should be created using the regional
        endpoint and stored in the same region as the Cloud SQL instance. The
        expected resource name format is
        <code>projects/{project}/locations/{location}/secrets/{secret}/versions/{secret_version}</code>.
        Used together with <code>--user</code>. If not specified, IAM database
        authentication is used.

     --row-limit=ROW_LIMIT
        Maximum number of rows to return. The default is unlimited.

     --user=USER
        The database user to authenticate as. Used together with
        <code>--password-secret-version</code>. If not specified, IAM database
        authentication is used.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha sql instances execute-sql

        $ gcloud beta sql instances execute-sql
```

### gcloud beta sql instances execute-sql

```text
NAME
    gcloud beta sql instances execute-sql - executes a statement on a Cloud SQL
        instance

SYNOPSIS
    gcloud beta sql instances execute-sql INSTANCE --sql=SQL
        [--database=DATABASE, -d DATABASE]
        [--partial-result-mode=PARTIAL_RESULT_MODE]
        [--password-secret-version=PASSWORD_SECRET_VERSION]
        [--row-limit=ROW_LIMIT] [--user=USER] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha sql instances execute-sql

```text
NAME
    gcloud alpha sql instances execute-sql - executes a statement on a Cloud
        SQL instance

SYNOPSIS
    gcloud alpha sql instances execute-sql INSTANCE --sql=SQL
        [--database=DATABASE, -d DATABASE]
        [--partial-result-mode=PARTIAL_RESULT_MODE]
        [--password-secret-version=PASSWORD_SECRET_VERSION]
        [--row-limit=ROW_LIMIT] [--user=USER] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud sql instances execute-sql` | `INSTANCE` | POSITIONAL ARGUMENTS | Cloud SQL instance ID. |
| `gcloud sql instances execute-sql` | `--sql=SQL` | REQUIRED FLAGS | SQL statement(s) to execute. |
| `gcloud sql instances execute-sql` | `--database=DATABASE, -d DATABASE` | OPTIONAL FLAGS | Database on which the statement is executed. |
| `gcloud sql instances execute-sql` | `--partial-result-mode=PARTIAL_RESULT_MODE` | OPTIONAL FLAGS | Controls how the API responds when the SQL execution result is incomplete due to size limit or other reasons. |
| `gcloud sql instances execute-sql` | `--password-secret-version=PASSWORD_SECRET_VERSION` | OPTIONAL FLAGS | The resource name of the Secret Manager secret holding the password for the database user. |
| `gcloud sql instances execute-sql` | `--row-limit=ROW_LIMIT` | OPTIONAL FLAGS | Maximum number of rows to return. |
| `gcloud sql instances execute-sql` | `--user=USER` | OPTIONAL FLAGS | The database user to authenticate as. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `execute-sql` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`INSTANCE_ID`, `SECRET_ID`), also in their descriptions.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/sql/instances/execute-sql (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
