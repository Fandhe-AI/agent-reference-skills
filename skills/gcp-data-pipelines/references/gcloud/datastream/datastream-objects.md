---
source: https://docs.cloud.google.com/sdk/gcloud/reference/datastream/objects
---

# gcloud datastream objects

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud datastream objects describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`OBJECT_ID`, `STREAM_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud datastream objects describe - show details about a Stream object

SYNOPSIS
    gcloud datastream objects describe
        (OBJECT : --location=LOCATION --stream=STREAM)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Show details about a Stream object.

EXAMPLES
    To show details about a stream object, run:

        $ gcloud datastream objects describe OBJECT_ID --stream=STREAM_ID \
            --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Stream object resource - The Stream object you want to describe. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument object on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       OBJECT
          ID of the stream_object or fully qualified identifier for the
          stream_object.

          To set the object attribute:
          + provide the argument object on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the resources.

          To set the location attribute:
          + provide the argument object on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --stream=STREAM
          The stream name.

          To set the stream attribute:
          + provide the argument object on the command line with a fully
            specified name;
          + provide the argument --stream on the command line.

FLAGS
     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the datastream/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/datastream/

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.
```

### gcloud datastream objects list

```text
NAME
    gcloud datastream objects list - list a Datastream stream objects

SYNOPSIS
    gcloud datastream objects list (--stream=STREAM : --location=LOCATION)
        [--endpoint-mode=ENDPOINT_MODE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List stream objects.

EXAMPLES
    To list all objects in a stream and location 'us-central1', run:

        $ gcloud datastream objects list --stream=my-stream \
          --location=us-central1

REQUIRED FLAGS
     Stream resource - The stream to list objects for. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument --stream on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --stream=STREAM
          ID of the stream or fully qualified identifier for the stream.

          To set the stream attribute:
          + provide the argument --stream on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          The Cloud location for the stream.

          To set the location attribute:
          + provide the argument --stream on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

FLAGS
     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

LIST COMMAND FLAGS
     --filter=EXPRESSION
        Apply a Boolean filter EXPRESSION to each resource item to be listed.
        If the expression evaluates True, then that item is listed. For more
        details and examples of filter expressions, run $ gcloud topic filters.
        This flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --limit=LIMIT
        Maximum number of resources to list. The default is unlimited. This
        flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --page-size=PAGE_SIZE
        Some services group resource list output into pages. This flag
        specifies the maximum number of resources per page. The default is
        determined by the service if it supports paging, otherwise it is
        unlimited (no paging). Paging may be applied before or after --filter
        and --limit depending on the service.

     --sort-by=[FIELD,...]
        Comma-separated list of resource field key names to sort by. The
        default order is ascending. Prefix a field with ``~'' for descending
        order on that field. This flag interacts with other flags that are
        applied in this order: --flatten, --sort-by, --filter, --limit.

     --uri
        Print a list of resource URIs instead of the default output, and change
        the command output to a list of URIs. If this flag is used with
        --format, the formatting is applied on this URI list. To display URIs
        alongside other keys instead, use the uri() transform.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the datastream/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/datastream/

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.
```

### gcloud datastream objects lookup

```text
NAME
    gcloud datastream objects lookup - lookup a Datastream stream object

SYNOPSIS
    gcloud datastream objects lookup
        (--salesforce-object-name=SALESFORCE_OBJECT_NAME
          | --mysql-database=MYSQL_DATABASE --mysql-table=MYSQL_TABLE
          | --oracle-schema=ORACLE_SCHEMA --oracle-table=ORACLE_TABLE
          | --postgresql-schema=POSTGRESQL_SCHEMA
          --postgresql-table=POSTGRESQL_TABLE
          | [--spanner-table=SPANNER_TABLE : --spanner-schema=SPANNER_SCHEMA]
          | --sqlserver-schema=SQLSERVER_SCHEMA
          --sqlserver-table=SQLSERVER_TABLE)
        (--stream=STREAM : --location=LOCATION) [--endpoint-mode=ENDPOINT_MODE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Lookup a stream object by its source object identifier (e.g. schema.table)

EXAMPLES
    To lookup an existing Mysql stream object:

        $ gcloud datastream objects lookup --stream=my-stream \
          --location=us-central1 --mysql-database=my-db \
          --mysql-table=my-table

    To lookup an existing Oracle stream object:

        $ gcloud datastream objects lookup --stream=my-stream \
          --location=us-central1 --oracle-schema=my-schema \
          --oracle-table=my-table

    To lookup an existing PostgreSQL stream object:

        $ gcloud datastream objects lookup --stream=my-stream \
          --location=us-central1 --postgresql-schema=my-schema \
          --postgresql-table=my-table

    To lookup an existing SQL Server stream object:

        $ gcloud datastream objects lookup --stream=my-stream \
           --location=us-central1 --sqlserver-schema=my-schema \
           --sqlserver-table=my-table

    To lookup an existing Salesforce stream object:

        $ gcloud datastream objects lookup --stream=my-stream \
           --location=us-central1 --salesforce-object-name=my-object

REQUIRED FLAGS
     Exactly one of these must be specified:

       --salesforce-object-name=SALESFORCE_OBJECT_NAME
          Salesforce object name.

       --mysql-database=MYSQL_DATABASE
          Mysql database for the object.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --mysql-table=MYSQL_TABLE
          Mysql table for the object.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --oracle-schema=ORACLE_SCHEMA
          Oracle schema for the object.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --oracle-table=ORACLE_TABLE
          Oracle table for the object.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --postgresql-schema=POSTGRESQL_SCHEMA
          PostgreSQL schema for the object.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --postgresql-table=POSTGRESQL_TABLE
          PostgreSQL table for the object.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --spanner-table=SPANNER_TABLE
          Spanner table name.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --spanner-schema=SPANNER_SCHEMA
          Spanner schema name.

       --sqlserver-schema=SQLSERVER_SCHEMA
          SQL Server schema for the object.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --sqlserver-table=SQLSERVER_TABLE
          SQL Server table for the object.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

     Stream resource - The stream to list objects for. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument --stream on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --stream=STREAM
          ID of the stream or fully qualified identifier for the stream.

          To set the stream attribute:
          + provide the argument --stream on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          The Cloud location for the stream.

          To set the location attribute:
          + provide the argument --stream on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

OPTIONAL FLAGS
     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.
```

### gcloud datastream objects start-backfill

Adapted (not in the official docs): in this help text, the `start-backfill` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`OBJECT_ID`, `STREAM_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud datastream objects start-backfill - start a backfill job for a
        Stream object

SYNOPSIS
    gcloud datastream objects start-backfill
        (OBJECT : --location=LOCATION --stream=STREAM)
        [--endpoint-mode=ENDPOINT_MODE] [--sql-where-clause=SQL_WHERE_CLAUSE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Start a backfill job for a Stream object.

EXAMPLES
    To start a stream object backfill job, run:

        $ gcloud datastream objects start-backfill OBJECT_ID \
            --stream=STREAM_ID --location=us-central1 \
            --project=PROJECT_ID

    To start a stream object backfill job with a WHERE clause, run:

        $ gcloud datastream objects start-backfill OBJECT_ID \
            --stream=STREAM_ID --location=us-central1 \
            --sql-where-clause="t.key1 = 'value1'" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Stream object resource - The Stream object you want to start backfill for.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument object on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       OBJECT
          ID of the stream_object or fully qualified identifier for the
          stream_object.

          To set the object attribute:
          + provide the argument object on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the resources.

          To set the location attribute:
          + provide the argument object on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --stream=STREAM
          The stream name.

          To set the stream attribute:
          + provide the argument object on the command line with a fully
            specified name;
          + provide the argument --stream on the command line.

FLAGS
     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

     Optional event filter.

     --sql-where-clause=SQL_WHERE_CLAUSE
        A SQL-query WHERE clause selecting which data should be included, not
        including the "WHERE" keyword itself. e.g., t.key1 = 'value1' AND
        t.key2 = 'value2'. Only supported for SQL sources.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the datastream/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/datastream/

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.
```

### gcloud datastream objects stop-backfill

Adapted (not in the official docs): in this help text, the `stop-backfill` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`OBJECT_ID`, `STREAM_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud datastream objects stop-backfill - stop a backfill job for a Stream
        object

SYNOPSIS
    gcloud datastream objects stop-backfill
        (OBJECT : --location=LOCATION --stream=STREAM)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Stop a backfill job for a Stream object.

EXAMPLES
    To stop a stream object backfill job, run:

        $ gcloud datastream objects stop-backfill OBJECT_ID \
            --stream=STREAM_ID --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Stream object resource - The Stream object you want to stop backfill for.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument object on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       OBJECT
          ID of the stream_object or fully qualified identifier for the
          stream_object.

          To set the object attribute:
          + provide the argument object on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the resources.

          To set the location attribute:
          + provide the argument object on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --stream=STREAM
          The stream name.

          To set the stream attribute:
          + provide the argument object on the command line with a fully
            specified name;
          + provide the argument --stream on the command line.

FLAGS
     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the datastream/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/datastream/

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud datastream objects describe` | `OBJECT` | POSITIONAL ARGUMENTS | ID of the stream\_object or fully qualified identifier for the stream\_object. |
| `gcloud datastream objects describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the resources. |
| `gcloud datastream objects describe` | `--stream=STREAM` | POSITIONAL ARGUMENTS | The stream name. |
| `gcloud datastream objects describe` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud datastream objects list` | `--stream=STREAM` | REQUIRED FLAGS | ID of the stream or fully qualified identifier for the stream. |
| `gcloud datastream objects list` | `--location=LOCATION` | REQUIRED FLAGS | The Cloud location for the stream. |
| `gcloud datastream objects list` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud datastream objects list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud datastream objects list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud datastream objects list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud datastream objects list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud datastream objects list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud datastream objects lookup` | `--salesforce-object-name=SALESFORCE_OBJECT_NAME` | REQUIRED FLAGS | Salesforce object name. |
| `gcloud datastream objects lookup` | `--mysql-database=MYSQL_DATABASE` | REQUIRED FLAGS | Mysql database for the object. |
| `gcloud datastream objects lookup` | `--mysql-table=MYSQL_TABLE` | REQUIRED FLAGS | Mysql table for the object. |
| `gcloud datastream objects lookup` | `--oracle-schema=ORACLE_SCHEMA` | REQUIRED FLAGS | Oracle schema for the object. |
| `gcloud datastream objects lookup` | `--oracle-table=ORACLE_TABLE` | REQUIRED FLAGS | Oracle table for the object. |
| `gcloud datastream objects lookup` | `--postgresql-schema=POSTGRESQL_SCHEMA` | REQUIRED FLAGS | PostgreSQL schema for the object. |
| `gcloud datastream objects lookup` | `--postgresql-table=POSTGRESQL_TABLE` | REQUIRED FLAGS | PostgreSQL table for the object. |
| `gcloud datastream objects lookup` | `--spanner-table=SPANNER_TABLE` | REQUIRED FLAGS | Spanner table name. |
| `gcloud datastream objects lookup` | `--spanner-schema=SPANNER_SCHEMA` | REQUIRED FLAGS | Spanner schema name. |
| `gcloud datastream objects lookup` | `--sqlserver-schema=SQLSERVER_SCHEMA` | REQUIRED FLAGS | SQL Server schema for the object. |
| `gcloud datastream objects lookup` | `--sqlserver-table=SQLSERVER_TABLE` | REQUIRED FLAGS | SQL Server table for the object. |
| `gcloud datastream objects lookup` | `--stream=STREAM` | REQUIRED FLAGS | ID of the stream or fully qualified identifier for the stream. |
| `gcloud datastream objects lookup` | `--location=LOCATION` | REQUIRED FLAGS | The Cloud location for the stream. |
| `gcloud datastream objects lookup` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |
| `gcloud datastream objects start-backfill` | `OBJECT` | POSITIONAL ARGUMENTS | ID of the stream\_object or fully qualified identifier for the stream\_object. |
| `gcloud datastream objects start-backfill` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the resources. |
| `gcloud datastream objects start-backfill` | `--stream=STREAM` | POSITIONAL ARGUMENTS | The stream name. |
| `gcloud datastream objects start-backfill` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud datastream objects start-backfill` | `--sql-where-clause=SQL_WHERE_CLAUSE` | FLAGS | A SQL-query WHERE clause selecting which data should be included, not including the "WHERE" keyword itself. e.g., t.key1 = 'value1' AND t.key2 = 'value2'. |
| `gcloud datastream objects stop-backfill` | `OBJECT` | POSITIONAL ARGUMENTS | ID of the stream\_object or fully qualified identifier for the stream\_object. |
| `gcloud datastream objects stop-backfill` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the resources. |
| `gcloud datastream objects stop-backfill` | `--stream=STREAM` | POSITIONAL ARGUMENTS | The stream name. |
| `gcloud datastream objects stop-backfill` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `start-backfill` / `stop-backfill` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`OBJECT_ID`, `STREAM_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/datastream/objects (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
