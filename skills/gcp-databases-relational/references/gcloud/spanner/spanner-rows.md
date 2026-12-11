---
source: https://docs.cloud.google.com/sdk/gcloud/reference/spanner/rows
---

# gcloud spanner rows

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud spanner rows delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`DATABASE_ID`, `INSTANCE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud spanner rows delete - delete a row in a Cloud Spanner database

SYNOPSIS
    gcloud spanner rows delete --keys=[KEY,...] --table=TABLE
        (--database=DATABASE : --instance=INSTANCE) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete a row with primary keys of SingerId=1,SingName=abc in table
    Singers under DATABASE_ID and INSTANCE_ID, run:

        $ gcloud spanner rows delete --table=Singers \
          --database=DATABASE_ID --instance=INSTANCE_ID --keys=1,abc \
          --project=PROJECT_ID

REQUIRED FLAGS
     --keys=[KEY,...]
        The primary key values of the row to delete.

     --table=TABLE
        The Cloud Spanner table name.

     Database resource - The Cloud Spanner database in which to delete a row.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --database on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --database=DATABASE
          ID of the database or fully qualified identifier for the database.

          To set the database attribute:
          + provide the argument --database on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --instance=INSTANCE
          The Cloud Spanner instance for the database.

          To set the instance attribute:
          + provide the argument --database on the command line with a fully
            specified name;
          + provide the argument --instance on the command line;
          + set the property spanner/instance.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha spanner rows delete

        $ gcloud beta spanner rows delete
```

### gcloud spanner rows insert

Adapted (not in the official docs): in this help text, the `insert` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`DATABASE_ID`, `INSTANCE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud spanner rows insert - insert a row in a Cloud Spanner database

SYNOPSIS
    gcloud spanner rows insert --data=[COLUMN_NAME=VALUE,...] --table=TABLE
        (--database=DATABASE : --instance=INSTANCE) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To insert a row with SingerId=1,SingName=abc in table Singers under
    DATABASE_ID and INSTANCE_ID, run:

        $ gcloud spanner rows insert --table=Singers \
            --database=DATABASE_ID --instance=INSTANCE_ID \
            --data=SingerId=1,SingerName=abc \
            --project=PROJECT_ID

        $ gcloud spanner rows insert --table=Singers \
            --database=DATABASE_ID --instance=INSTANCE_ID \
            --flags-file=path/to/file.yaml \
            --project=PROJECT_ID

REQUIRED FLAGS
     --data=[COLUMN_NAME=VALUE,...]
        The column names and values for the row being added. For complicated
        input values, such as arrays, use the --flags-file flag. See $ gcloud
        topic flags-file for more information.

     --table=TABLE
        The Cloud Spanner table name.

     Database resource - The Cloud Spanner database in which to insert a row.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --database on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --database=DATABASE
          ID of the database or fully qualified identifier for the database.

          To set the database attribute:
          + provide the argument --database on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --instance=INSTANCE
          The Cloud Spanner instance for the database.

          To set the instance attribute:
          + provide the argument --database on the command line with a fully
            specified name;
          + provide the argument --instance on the command line;
          + set the property spanner/instance.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha spanner rows insert

        $ gcloud beta spanner rows insert
```

### gcloud spanner rows update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`DATABASE_ID`, `INSTANCE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud spanner rows update - update a row in a Cloud Spanner database

SYNOPSIS
    gcloud spanner rows update --data=[COLUMN_NAME=VALUE,...] --table=TABLE
        (--database=DATABASE : --instance=INSTANCE) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update a row with SingerId=1,SingName=abc in table Singers under
    DATABASE_ID and INSTANCE_ID, run:

        $ gcloud spanner rows update --table=Singers \
            --database=DATABASE_ID --instance=INSTANCE_ID \
            --data=SingerId=1,SingerName=abc \
            --project=PROJECT_ID

        $ gcloud spanner rows update --table=Singers \
            --database=DATABASE_ID --instance=INSTANCE_ID \
            --flags-file=path/to/file.yaml \
            --project=PROJECT_ID

REQUIRED FLAGS
     --data=[COLUMN_NAME=VALUE,...]
        The column names and values for the row being updated. For complicated
        input values, such as arrays, use the --flags-file flag. See $ gcloud
        topic flags-file for more information.

     --table=TABLE
        The Cloud Spanner table name.

     Database resource - The Cloud Spanner database in which to update a row.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --database on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --database=DATABASE
          ID of the database or fully qualified identifier for the database.

          To set the database attribute:
          + provide the argument --database on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --instance=INSTANCE
          The Cloud Spanner instance for the database.

          To set the instance attribute:
          + provide the argument --database on the command line with a fully
            specified name;
          + provide the argument --instance on the command line;
          + set the property spanner/instance.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha spanner rows update

        $ gcloud beta spanner rows update
```

### gcloud beta spanner rows delete

```text
NAME
    gcloud beta spanner rows delete - delete a row in a Cloud Spanner database

SYNOPSIS
    gcloud beta spanner rows delete --keys=[KEY,...] --table=TABLE
        (--database=DATABASE : --instance=INSTANCE) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta spanner rows insert

```text
NAME
    gcloud beta spanner rows insert - insert a row in a Cloud Spanner database

SYNOPSIS
    gcloud beta spanner rows insert --data=[COLUMN_NAME=VALUE,...]
        --table=TABLE (--database=DATABASE : --instance=INSTANCE)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta spanner rows update

```text
NAME
    gcloud beta spanner rows update - update a row in a Cloud Spanner database

SYNOPSIS
    gcloud beta spanner rows update --data=[COLUMN_NAME=VALUE,...]
        --table=TABLE (--database=DATABASE : --instance=INSTANCE)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha spanner rows delete

```text
NAME
    gcloud alpha spanner rows delete - delete a row in a Cloud Spanner database

SYNOPSIS
    gcloud alpha spanner rows delete --keys=[KEY,...] --table=TABLE
        (--database=DATABASE : --instance=INSTANCE) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha spanner rows insert

```text
NAME
    gcloud alpha spanner rows insert - insert a row in a Cloud Spanner database

SYNOPSIS
    gcloud alpha spanner rows insert --data=[COLUMN_NAME=VALUE,...]
        --table=TABLE (--database=DATABASE : --instance=INSTANCE)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha spanner rows update

```text
NAME
    gcloud alpha spanner rows update - update a row in a Cloud Spanner database

SYNOPSIS
    gcloud alpha spanner rows update --data=[COLUMN_NAME=VALUE,...]
        --table=TABLE (--database=DATABASE : --instance=INSTANCE)
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud spanner rows delete` | `--keys=[KEY,...]` | REQUIRED FLAGS | The primary key values of the row to delete. |
| `gcloud spanner rows delete` | `--table=TABLE` | REQUIRED FLAGS | The Cloud Spanner table name. |
| `gcloud spanner rows delete` | `--database=DATABASE` | REQUIRED FLAGS | ID of the database or fully qualified identifier for the database. |
| `gcloud spanner rows delete` | `--instance=INSTANCE` | REQUIRED FLAGS | The Cloud Spanner instance for the database. |
| `gcloud spanner rows insert` | `--data=[COLUMN_NAME=VALUE,...]` | REQUIRED FLAGS | The column names and values for the row being added. |
| `gcloud spanner rows insert` | `--table=TABLE` | REQUIRED FLAGS | The Cloud Spanner table name. |
| `gcloud spanner rows insert` | `--database=DATABASE` | REQUIRED FLAGS | ID of the database or fully qualified identifier for the database. |
| `gcloud spanner rows insert` | `--instance=INSTANCE` | REQUIRED FLAGS | The Cloud Spanner instance for the database. |
| `gcloud spanner rows update` | `--data=[COLUMN_NAME=VALUE,...]` | REQUIRED FLAGS | The column names and values for the row being updated. |
| `gcloud spanner rows update` | `--table=TABLE` | REQUIRED FLAGS | The Cloud Spanner table name. |
| `gcloud spanner rows update` | `--database=DATABASE` | REQUIRED FLAGS | ID of the database or fully qualified identifier for the database. |
| `gcloud spanner rows update` | `--instance=INSTANCE` | REQUIRED FLAGS | The Cloud Spanner instance for the database. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` / `insert` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`DATABASE_ID`, `INSTANCE_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/spanner/rows (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
