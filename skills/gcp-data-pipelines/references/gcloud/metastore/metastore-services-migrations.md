---
source: https://docs.cloud.google.com/sdk/gcloud/reference/metastore/services/migrations
---

# gcloud metastore services migrations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud metastore services migrations delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`MIGRATION_ID`, `SERVICE_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud metastore services migrations delete - delete a migration

SYNOPSIS
    gcloud metastore services migrations delete
        (MIGRATION : --location=LOCATION --service=SERVICE) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a migration.

    If run asynchronously with --async, exits after printing an operation name
    that can be used to poll the status of the deletion via:

        gcloud metastore operations describe

EXAMPLES
    To delete a migration named MIGRATION_ID for the service SERVICE_ID, run:

        $ gcloud metastore services migrations delete MIGRATION_ID \
          --service=SERVICE_ID \
          --project=PROJECT_ID \
          --location=LOCATION

POSITIONAL ARGUMENTS
     Migration resource - Migration to delete. The arguments in this group can
     be used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument migration on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MIGRATION
          ID of the migration or fully qualified identifier for the migration.

          To set the migration attribute:
          + provide the argument migration on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the Dataproc Metastore service.

          If not specified, will use default metastore/location.

          To set the location attribute:
          + provide the argument migration on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property metastore/location.

       --service=SERVICE
          The identifier of the Dataproc Metastore service

          To set the service attribute:
          + provide the argument migration on the command line with a fully
            specified name;
          + provide the argument --service on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the metastore/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/dataproc-metastore/docs

NOTES
    These variants are also available:

        $ gcloud alpha metastore services migrations delete

        $ gcloud beta metastore services migrations delete
```

### gcloud metastore services migrations describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`MIGRATION_ID`, `SERVICE_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires with the short ID, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud metastore services migrations describe - describe a migration

SYNOPSIS
    gcloud metastore services migrations describe
        (MIGRATION : --location=LOCATION --service=SERVICE)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a migration.

    Displays all details of a migration given a migration ID.

EXAMPLES
    To describe a migration with the ID MIGRATION_ID under service SERVICE_ID,
    run:

        $ gcloud metastore services migrations describe MIGRATION_ID \
            --service=SERVICE_ID \
            --project=PROJECT_ID \
            --location=LOCATION

POSITIONAL ARGUMENTS
     Migration resource - Arguments and flags that specify the migration you
     want to describe. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument migration on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MIGRATION
          ID of the migration or fully qualified identifier for the migration.

          To set the migration attribute:
          + provide the argument migration on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the Dataproc Metastore service.

          If not specified, will use default metastore/location.

          To set the location attribute:
          + provide the argument migration on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property metastore/location.

       --service=SERVICE
          The identifier of the Dataproc Metastore service

          To set the service attribute:
          + provide the argument migration on the command line with a fully
            specified name;
          + provide the argument --service on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the metastore/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/dataproc-metastore/docs

NOTES
    These variants are also available:

        $ gcloud alpha metastore services migrations describe

        $ gcloud beta metastore services migrations describe
```

### gcloud metastore services migrations list

Adapted (not in the official docs): in this help text, the `list` example adds `--location=LOCATION`, which the SYNOPSIS requires with the short ID (the project is left as the help gives it) (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud metastore services migrations list - list migrations for a Dataproc
        Metastore service

SYNOPSIS
    gcloud metastore services migrations list
        (--service=SERVICE : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Lists all migrations for the specified Dataproc Metastore service.

EXAMPLES
    To list all migrations for service my-service, run:

        $ gcloud metastore services migrations list --service=my-service \
            --location=LOCATION

REQUIRED FLAGS
     Service resource - The service to list the migrations for. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument --service on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --service=SERVICE
          ID of the service or fully qualified identifier for the service.

          To set the service attribute:
          + provide the argument --service on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          The location of the Dataproc Metastore service.

          If not specified, will use default metastore/location.

          To set the location attribute:
          + provide the argument --service on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property metastore/location.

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
    This command uses the metastore/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/dataproc-metastore/docs

NOTES
    These variants are also available:

        $ gcloud alpha metastore services migrations list

        $ gcloud beta metastore services migrations list
```

### gcloud metastore services migrations start

Adapted (not in the official docs): in this help text, the `start` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CATALOG_ID`, `CATALOG_ID_1`, `CATALOG_ID_2`, `SERVICE_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud metastore services migrations start - start the migration from a
        Dataproc Metastore service to Lakehouse runtime catalog(s)

SYNOPSIS
    gcloud metastore services migrations start (SERVICE : --location=LOCATION)
        [--async] [--conflict-policy=CONFLICT_POLICY] [--dry-run]
        [--migration-execution-id=MIGRATION_EXECUTION_ID]
        [--mode=MODE; default="backfill"] [--report-path=REPORT_PATH]
        [--hive-catalog=HIVE_CATALOG : --hive-databases=[HIVE_DATABASES,...]]
        [--iceberg-catalog=ICEBERG_CATALOG
          : --iceberg-namespaces=[ICEBERG_NAMESPACES,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Start the migration from a Dataproc Metastore service to Lakehouse runtime
    catalog(s).

    If run asynchronously with --async, exits after printing the operation name
    that can be used to poll the status of the migration operation via:

        gcloud metastore operations describe

EXAMPLES
    To start a one-shot backfill migration for service SERVICE_ID to a target
    Hive catalog:

        $ gcloud metastore services migrations start SERVICE_ID \
            --location=us-central1 --mode=backfill \
            --hive-catalog=projects/PROJECT_ID/catalogs/CATALOG_ID \
            --project=PROJECT_ID

    To start a migration with specific Hive databases and Iceberg namespaces:

        $ gcloud metastore services migrations start SERVICE_ID \
            --location=us-central1 --mode=backfill \
            --hive-catalog=projects/PROJECT_ID/catalogs/CATALOG_ID_1 \
            --hive-databases=db1,db2 \
            --iceberg-catalog=projects/PROJECT_ID/catalogs/CATALOG_ID_2 --iceberg-namespaces=ns1,ns2 \
            --project=PROJECT_ID

    To run a dry-run migration without applying changes:

        $ gcloud metastore services migrations start SERVICE_ID \
            --location=us-central1 --dry-run \
            --hive-catalog=projects/PROJECT_ID/catalogs/CATALOG_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Service resource - Dataproc Metastore service to start the migration on.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument service on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SERVICE
          ID of the service or fully qualified identifier for the service.

          To set the service attribute:
          + provide the argument service on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the Dataproc Metastore service.

          If not specified, will use default metastore/location.

          To set the location attribute:
          + provide the argument service on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property metastore/location.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --conflict-policy=CONFLICT_POLICY
        Policy to handle conflicts when migrating resources, defaults to SKIP
        if not specified. CONFLICT_POLICY must be one of:

         overwrite
            Update resources that already exist in the target catalog.

         skip
            Skip migrating resources that already exist in the target catalog.

     --dry-run
        If true, performs discovery of requested resources and analysis against
        the target catalog to come up with a plan for each resource (e.g.
        Create, Update, Skip, etc.). No metadata is actually migrated.

     --migration-execution-id=MIGRATION_EXECUTION_ID
        ID to use for the migration execution, which will become the final
        component of the migration execution's resource name. If not specified,
        a UUID will be generated.

        This value must be between 2 and 63 characters long inclusive, begin
        with a letter, end with a letter or number, and valid characters are
        [a-z0-9-].

     --mode=MODE; default="backfill"
        Execution mode of the migration. MODE must be (only one value is
        supported):

         backfill
            Performs the metadata migration of requested resources. The
            migration completes once the backfill is finished.

     --report-path=REPORT_PATH
        Cloud Storage path where the backfill / dry run report should be
        written. If not provided, the report will be generated in the service's
        artifacts bucket. Format: "gs://path/to/folder".

     Configuration for migrating Hive tables to a BigLake Hive catalog.

     --hive-catalog=HIVE_CATALOG
        Target catalog for migrated databases and tables. Format:
        "projects/{project_id_or_number}/catalogs/{catalog_id}"

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --hive-databases=[HIVE_DATABASES,...]
        Comma-separated list of databases to migrate to the Hive catalog.
        Defaults to * (migrate all databases). Note: If Iceberg tables exist in
        these databases, they will only be migrated if --iceberg-catalog is
        also specified.

     Configuration for migrating Iceberg tables to a BigLake Iceberg REST
     catalog.

     --iceberg-catalog=ICEBERG_CATALOG
        Target catalog for migrated Iceberg metadata. Format:
        "projects/{project_id_or_number}/catalogs/{catalog_id}"

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --iceberg-namespaces=[ICEBERG_NAMESPACES,...]
        Comma-separated list of namespaces to migrate to the Iceberg REST
        catalog. Defaults to * (migrate all namespaces). Note: If Hive tables
        exist in these namespaces, they will only be migrated if --hive-catalog
        is also specified.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the metastore/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/dataproc-metastore/docs

NOTES
    These variants are also available:

        $ gcloud alpha metastore services migrations start

        $ gcloud beta metastore services migrations start
```

### gcloud beta metastore services migrations cancel

```text
NAME
    gcloud beta metastore services migrations cancel - cancel the migration to
        Dataproc Metastore service

SYNOPSIS
    gcloud beta metastore services migrations cancel
        (SERVICE : --location=LOCATION) [--async] [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud beta metastore services migrations cancel SERVICE_ID \
    --location=LOCATION \
    --project=PROJECT_ID
```

### gcloud beta metastore services migrations complete

```text
NAME
    gcloud beta metastore services migrations complete - complete the migration
        to Dataproc Metastore service

SYNOPSIS
    gcloud beta metastore services migrations complete
        (SERVICE : --location=LOCATION) [--async] [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud beta metastore services migrations complete SERVICE_ID \
    --location=LOCATION \
    --project=PROJECT_ID
```

### gcloud beta metastore services migrations delete

```text
NAME
    gcloud beta metastore services migrations delete - delete a migration

SYNOPSIS
    gcloud beta metastore services migrations delete
        (MIGRATION : --location=LOCATION --service=SERVICE) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta metastore services migrations describe

```text
NAME
    gcloud beta metastore services migrations describe - describe a migration

SYNOPSIS
    gcloud beta metastore services migrations describe
        (MIGRATION : --location=LOCATION --service=SERVICE)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta metastore services migrations list

```text
NAME
    gcloud beta metastore services migrations list - list migrations for a
        Dataproc Metastore service

SYNOPSIS
    gcloud beta metastore services migrations list
        (--service=SERVICE : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta metastore services migrations start

```text
NAME
    gcloud beta metastore services migrations start - start the migration from
        a Dataproc Metastore service to Lakehouse runtime catalog(s)

SYNOPSIS
    gcloud beta metastore services migrations start
        (SERVICE : --location=LOCATION) [--async]
        [--conflict-policy=CONFLICT_POLICY] [--dry-run]
        [--migration-execution-id=MIGRATION_EXECUTION_ID]
        [--mode=MODE; default="backfill"] [--report-path=REPORT_PATH]
        [--hive-catalog=HIVE_CATALOG : --hive-databases=[HIVE_DATABASES,...]]
        [--iceberg-catalog=ICEBERG_CATALOG
          : --iceberg-namespaces=[ICEBERG_NAMESPACES,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha metastore services migrations cancel

```text
NAME
    gcloud alpha metastore services migrations cancel - cancel the migration to
        Dataproc Metastore service

SYNOPSIS
    gcloud alpha metastore services migrations cancel
        (SERVICE : --location=LOCATION) [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha metastore services migrations complete

```text
NAME
    gcloud alpha metastore services migrations complete - complete the
        migration to Dataproc Metastore service

SYNOPSIS
    gcloud alpha metastore services migrations complete
        (SERVICE : --location=LOCATION) [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha metastore services migrations delete

```text
NAME
    gcloud alpha metastore services migrations delete - delete a migration

SYNOPSIS
    gcloud alpha metastore services migrations delete
        (MIGRATION : --location=LOCATION --service=SERVICE) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha metastore services migrations describe

```text
NAME
    gcloud alpha metastore services migrations describe - describe a migration

SYNOPSIS
    gcloud alpha metastore services migrations describe
        (MIGRATION : --location=LOCATION --service=SERVICE)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha metastore services migrations list

```text
NAME
    gcloud alpha metastore services migrations list - list migrations for a
        Dataproc Metastore service

SYNOPSIS
    gcloud alpha metastore services migrations list
        (--service=SERVICE : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha metastore services migrations start

```text
NAME
    gcloud alpha metastore services migrations start - start the migration from
        a Dataproc Metastore service to Lakehouse runtime catalog(s)

SYNOPSIS
    gcloud alpha metastore services migrations start
        (SERVICE : --location=LOCATION) [--async]
        [--conflict-policy=CONFLICT_POLICY] [--dry-run]
        [--migration-execution-id=MIGRATION_EXECUTION_ID]
        [--mode=MODE; default="backfill"] [--report-path=REPORT_PATH]
        [--hive-catalog=HIVE_CATALOG : --hive-databases=[HIVE_DATABASES,...]]
        [--iceberg-catalog=ICEBERG_CATALOG
          : --iceberg-namespaces=[ICEBERG_NAMESPACES,...]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud metastore services migrations delete` | `MIGRATION` | POSITIONAL ARGUMENTS | ID of the migration or fully qualified identifier for the migration. |
| `gcloud metastore services migrations delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataproc Metastore service. |
| `gcloud metastore services migrations delete` | `--service=SERVICE` | POSITIONAL ARGUMENTS | The identifier of the Dataproc Metastore service |
| `gcloud metastore services migrations delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud metastore services migrations describe` | `MIGRATION` | POSITIONAL ARGUMENTS | ID of the migration or fully qualified identifier for the migration. |
| `gcloud metastore services migrations describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataproc Metastore service. |
| `gcloud metastore services migrations describe` | `--service=SERVICE` | POSITIONAL ARGUMENTS | The identifier of the Dataproc Metastore service |
| `gcloud metastore services migrations list` | `--service=SERVICE` | REQUIRED FLAGS | ID of the service or fully qualified identifier for the service. |
| `gcloud metastore services migrations list` | `--location=LOCATION` | REQUIRED FLAGS | The location of the Dataproc Metastore service. |
| `gcloud metastore services migrations list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud metastore services migrations list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud metastore services migrations list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud metastore services migrations list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud metastore services migrations list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud metastore services migrations start` | `SERVICE` | POSITIONAL ARGUMENTS | ID of the service or fully qualified identifier for the service. |
| `gcloud metastore services migrations start` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataproc Metastore service. |
| `gcloud metastore services migrations start` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud metastore services migrations start` | `--conflict-policy=CONFLICT_POLICY` | FLAGS | Policy to handle conflicts when migrating resources, defaults to SKIP if not specified. |
| `gcloud metastore services migrations start` | `--dry-run` | FLAGS | If true, performs discovery of requested resources and analysis against the target catalog to come up with a plan for each resource (e.g. Create, Update, Skip, etc.). |
| `gcloud metastore services migrations start` | `--migration-execution-id=MIGRATION_EXECUTION_ID` | FLAGS | ID to use for the migration execution, which will become the final component of the migration execution's resource name. |
| `gcloud metastore services migrations start` | `--mode=MODE` | FLAGS | Execution mode of the migration. Default: "backfill". |
| `gcloud metastore services migrations start` | `--report-path=REPORT_PATH` | FLAGS | Cloud Storage path where the backfill / dry run report should be written. |
| `gcloud metastore services migrations start` | `--hive-catalog=HIVE_CATALOG` | FLAGS | Target catalog for migrated databases and tables. |
| `gcloud metastore services migrations start` | `--hive-databases=[HIVE_DATABASES,...]` | FLAGS | Comma-separated list of databases to migrate to the Hive catalog. |
| `gcloud metastore services migrations start` | `--iceberg-catalog=ICEBERG_CATALOG` | FLAGS | Target catalog for migrated Iceberg metadata. |
| `gcloud metastore services migrations start` | `--iceberg-namespaces=[ICEBERG_NAMESPACES,...]` | FLAGS | Comma-separated list of namespaces to migrate to the Iceberg REST catalog. |
| `gcloud beta metastore services migrations cancel` | `SERVICE` | POSITIONAL ARGUMENTS | ID of the service or fully qualified identifier for the service. |
| `gcloud beta metastore services migrations cancel` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataproc Metastore service. |
| `gcloud beta metastore services migrations cancel` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta metastore services migrations complete` | `SERVICE` | POSITIONAL ARGUMENTS | ID of the service or fully qualified identifier for the service. |
| `gcloud beta metastore services migrations complete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataproc Metastore service. |
| `gcloud beta metastore services migrations complete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud beta metastore services migrations cancel` / `gcloud beta metastore services migrations complete` have no EXAMPLES in any release track on this page; this page adds a minimal example after each help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out. Before running `gcloud beta metastore services migrations cancel` / `gcloud beta metastore services migrations complete`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` / `start` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`CATALOG_ID`, `CATALOG_ID_1`, `CATALOG_ID_2`, `MIGRATION_ID`, `SERVICE_ID`), also in their descriptions. Examples that omit the `--location` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it. Those that omit the `--location` that the SYNOPSIS requires with the short ID (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Corrected from the official docs (read-only examples): read-only examples that name the resource by a short ID omit `--location`, which the SYNOPSIS requires with it (gcloud 593.0.0 otherwise fails with "Error parsing [...]"); the examples here add `--location=LOCATION` and leave the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/metastore/services/migrations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
