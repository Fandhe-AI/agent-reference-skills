---
source: https://docs.cloud.google.com/sdk/gcloud/reference/biglake/hive/databases
---

# gcloud biglake hive databases

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud biglake hive databases create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CATALOG_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud biglake hive databases create - creates a BigLake Hive database

SYNOPSIS
    gcloud biglake hive databases create (DATABASE : --catalog=CATALOG)
        [--description=DESCRIPTION] [--location-uri=LOCATION_URI]
        [--parameters=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Creates a BigLake Hive database.

EXAMPLES
    To create a BigLake Hive database named my-database in catalog CATALOG_ID,
    run:

        $ gcloud biglake hive databases create my-database \
            --catalog=CATALOG_ID \
            --project=PROJECT_ID

    To create a BigLake Hive database named my-database in catalog CATALOG_ID,
    with bucket gs://my-bucket, parameters key1=value1,key2=value2 and
    description My new database, run:

        $ gcloud biglake hive databases create my-database \
            --catalog=CATALOG_ID --location-uri=gs://my-bucket \
            --description="My new database" \
            --parameters=key1=value1,key2=value2 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Hive database resource - The Hive Database to create. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument database on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DATABASE
          ID of the hive_database or fully qualified identifier for the
          hive_database.

          To set the database attribute:
          + provide the argument database on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --catalog=CATALOG
          Name of the Hive catalog to use.

          To set the catalog attribute:
          + provide the argument database on the command line with a fully
            specified name;
          + provide the argument --catalog on the command line.

FLAGS
     --description=DESCRIPTION
        Description of the Hive database.

     --location-uri=LOCATION_URI
        The Cloud Storage location path where the database data will be stored.
        Format: gs://bucket/path/to/database

     --parameters=[KEY=VALUE,...]
        Additional parameters associated with the database.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the biglake/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/bigquery/

NOTES
    These variants are also available:

        $ gcloud alpha biglake hive databases create

        $ gcloud beta biglake hive databases create
```

### gcloud biglake hive databases delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CATALOG_ID`, `DATABASE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud biglake hive databases delete - deletes a BigLake Hive database

SYNOPSIS
    gcloud biglake hive databases delete (DATABASE : --catalog=CATALOG)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Deletes a BigLake Hive database.

EXAMPLES
    To delete a BigLake Hive database named DATABASE_ID in catalog CATALOG_ID,
    run:

        $ gcloud biglake hive databases delete DATABASE_ID \
            --catalog=CATALOG_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Hive database resource - The Hive Database to delete. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument database on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DATABASE
          ID of the hive_database or fully qualified identifier for the
          hive_database.

          To set the database attribute:
          + provide the argument database on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --catalog=CATALOG
          Name of the Hive catalog to use.

          To set the catalog attribute:
          + provide the argument database on the command line with a fully
            specified name;
          + provide the argument --catalog on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the biglake/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/bigquery/

NOTES
    These variants are also available:

        $ gcloud alpha biglake hive databases delete

        $ gcloud beta biglake hive databases delete
```

### gcloud biglake hive databases describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CATALOG_ID`, `DATABASE_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud biglake hive databases describe - describes a BigLake Hive database

SYNOPSIS
    gcloud biglake hive databases describe (DATABASE : --catalog=CATALOG)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describes a BigLake Hive database.

EXAMPLES
    To describe a BigLake Hive database, run:

        $ gcloud biglake hive databases describe DATABASE_ID \
            --catalog=CATALOG_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Hive database resource - The Hive Database to describe. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument database on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DATABASE
          ID of the hive_database or fully qualified identifier for the
          hive_database.

          To set the database attribute:
          + provide the argument database on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --catalog=CATALOG
          Name of the Hive catalog to use.

          To set the catalog attribute:
          + provide the argument database on the command line with a fully
            specified name;
          + provide the argument --catalog on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the biglake/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/bigquery/

NOTES
    These variants are also available:

        $ gcloud alpha biglake hive databases describe

        $ gcloud beta biglake hive databases describe
```

### gcloud biglake hive databases get-iam-policy

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the `get-iam-policy` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CATALOG_ID`, `DATABASE_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud biglake hive databases get-iam-policy - get the IAM policy for a
        BigLake Hive catalog database

SYNOPSIS
    gcloud biglake hive databases get-iam-policy (DATABASE : --catalog=CATALOG)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Gets the IAM policy for a BigLake Hive catalog database.

EXAMPLES
    To get the IAM policy for the catalog CATALOG_ID and database DATABASE_ID
    run:

        $ gcloud biglake hive databases get-iam-policy DATABASE_ID \
            --catalog=CATALOG_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Database resource - The Hive Database to get the IAM policy for. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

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

       --catalog=CATALOG
          The Hive Catalog for the resource.

          To set the catalog attribute:
          + provide the argument database on the command line with a fully
            specified name;
          + provide the argument --catalog on the command line.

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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha biglake hive databases get-iam-policy

        $ gcloud beta biglake hive databases get-iam-policy
```

### gcloud biglake hive databases list

```text
NAME
    gcloud biglake hive databases list - list BigLake Hive databases in a
        catalog

SYNOPSIS
    gcloud biglake hive databases list --catalog=CATALOG [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List BigLake Hive databases in a catalog.

EXAMPLES
    To list all BigLake Hive databases in catalog my-catalog, run:

        $ gcloud biglake hive databases list --catalog=my-catalog

REQUIRED FLAGS
     Hive catalog resource - Arguments and flags that specify the Hive catalog
     to list databases from. This represents a Cloud resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument --catalog on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --catalog=CATALOG
          ID of the hive_catalog or fully qualified identifier for the
          hive_catalog.

          To set the catalog attribute:
          + provide the argument --catalog on the command line.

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
    This command uses the biglake/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/bigquery/

NOTES
    These variants are also available:

        $ gcloud alpha biglake hive databases list

        $ gcloud beta biglake hive databases list
```

### gcloud biglake hive databases set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud biglake hive databases set-iam-policy - set the IAM policy for a
        BigLake Hive catalog database

SYNOPSIS
    gcloud biglake hive databases set-iam-policy (DATABASE : --catalog=CATALOG)
        POLICY_FILE [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Sets the IAM policy for a BigLake Hive catalog database.

POSITIONAL ARGUMENTS
     Database resource - The Hive Database to set the IAM policy for. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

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

       --catalog=CATALOG
          The Hive Catalog for the resource.

          To set the catalog attribute:
          + provide the argument database on the command line with a fully
            specified name;
          + provide the argument --catalog on the command line.

     POLICY_FILE
        Path to a local JSON or YAML formatted file containing a valid policy.

        The output of the get-iam-policy command is a valid file, as is any
        JSON or YAML file conforming to the structure of a Policy
        (https://cloud.google.com/iam/reference/rest/v1/Policy).

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha biglake hive databases set-iam-policy

        $ gcloud beta biglake hive databases set-iam-policy
```

Adapted (not in the official docs): read-only example in place of the removed `set-iam-policy` example; it shows the current IAM policy of the same resource and changes nothing (see Notes).

```bash
gcloud biglake hive databases get-iam-policy DATABASE_ID \
    --catalog=CATALOG_ID \
    --project=PROJECT_ID
```

### gcloud biglake hive databases update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CATALOG_ID`, `DATABASE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud biglake hive databases update - updates a BigLake Hive database

SYNOPSIS
    gcloud biglake hive databases update (DATABASE : --catalog=CATALOG)
        [--description=DESCRIPTION] [--location-uri=LOCATION_URI]
        [--parameters=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Updates a BigLake Hive database.

EXAMPLES
    To update a BigLake Hive database named DATABASE_ID in catalog CATALOG_ID
    with a new location, description, and parameters, run:

        $ gcloud biglake hive databases update DATABASE_ID \
            --catalog=CATALOG_ID \
            --location-uri=gs://my-bucket/new-location \
            --description="Updated description" \
            --parameters=key1=value1,key2=value2 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Hive database resource - The Hive Database to update. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument database on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DATABASE
          ID of the hive_database or fully qualified identifier for the
          hive_database.

          To set the database attribute:
          + provide the argument database on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --catalog=CATALOG
          Name of the Hive catalog to use.

          To set the catalog attribute:
          + provide the argument database on the command line with a fully
            specified name;
          + provide the argument --catalog on the command line.

FLAGS
     --description=DESCRIPTION
        The description of the Hive database.

     --location-uri=LOCATION_URI
        The Cloud Storage location path where the database exists. Format:
        gs://bucket/path/to/database

     --parameters=[KEY=VALUE,...]
        Additional parameters associated with the Hive database.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the biglake/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/bigquery/

NOTES
    These variants are also available:

        $ gcloud alpha biglake hive databases update

        $ gcloud beta biglake hive databases update
```

### gcloud beta biglake hive databases create

```text
NAME
    gcloud beta biglake hive databases create - creates a BigLake Hive database

SYNOPSIS
    gcloud beta biglake hive databases create (DATABASE : --catalog=CATALOG)
        [--description=DESCRIPTION] [--location-uri=LOCATION_URI]
        [--parameters=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta biglake hive databases delete

```text
NAME
    gcloud beta biglake hive databases delete - deletes a BigLake Hive database

SYNOPSIS
    gcloud beta biglake hive databases delete (DATABASE : --catalog=CATALOG)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta biglake hive databases describe

```text
NAME
    gcloud beta biglake hive databases describe - describes a BigLake Hive
        database

SYNOPSIS
    gcloud beta biglake hive databases describe (DATABASE : --catalog=CATALOG)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta biglake hive databases get-iam-policy

```text
NAME
    gcloud beta biglake hive databases get-iam-policy - get the IAM policy for
        a BigLake Hive catalog database

SYNOPSIS
    gcloud beta biglake hive databases get-iam-policy
        (DATABASE : --catalog=CATALOG) [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta biglake hive databases list

```text
NAME
    gcloud beta biglake hive databases list - list BigLake Hive databases in a
        catalog

SYNOPSIS
    gcloud beta biglake hive databases list --catalog=CATALOG
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta biglake hive databases set-iam-policy

```text
NAME
    gcloud beta biglake hive databases set-iam-policy - set the IAM policy for
        a BigLake Hive catalog database

SYNOPSIS
    gcloud beta biglake hive databases set-iam-policy
        (DATABASE : --catalog=CATALOG) POLICY_FILE [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta biglake hive databases update

```text
NAME
    gcloud beta biglake hive databases update - updates a BigLake Hive database

SYNOPSIS
    gcloud beta biglake hive databases update (DATABASE : --catalog=CATALOG)
        [--description=DESCRIPTION] [--location-uri=LOCATION_URI]
        [--parameters=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha biglake hive databases create

```text
NAME
    gcloud alpha biglake hive databases create - creates a BigLake Hive
        database

SYNOPSIS
    gcloud alpha biglake hive databases create (DATABASE : --catalog=CATALOG)
        [--description=DESCRIPTION] [--location-uri=LOCATION_URI]
        [--parameters=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha biglake hive databases delete

```text
NAME
    gcloud alpha biglake hive databases delete - deletes a BigLake Hive
        database

SYNOPSIS
    gcloud alpha biglake hive databases delete (DATABASE : --catalog=CATALOG)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha biglake hive databases describe

```text
NAME
    gcloud alpha biglake hive databases describe - describes a BigLake Hive
        database

SYNOPSIS
    gcloud alpha biglake hive databases describe (DATABASE : --catalog=CATALOG)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha biglake hive databases get-iam-policy

```text
NAME
    gcloud alpha biglake hive databases get-iam-policy - get the IAM policy for
        a BigLake Hive catalog database

SYNOPSIS
    gcloud alpha biglake hive databases get-iam-policy
        (DATABASE : --catalog=CATALOG) [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha biglake hive databases list

```text
NAME
    gcloud alpha biglake hive databases list - list BigLake Hive databases in a
        catalog

SYNOPSIS
    gcloud alpha biglake hive databases list --catalog=CATALOG
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha biglake hive databases set-iam-policy

```text
NAME
    gcloud alpha biglake hive databases set-iam-policy - set the IAM policy for
        a BigLake Hive catalog database

SYNOPSIS
    gcloud alpha biglake hive databases set-iam-policy
        (DATABASE : --catalog=CATALOG) POLICY_FILE [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha biglake hive databases update

```text
NAME
    gcloud alpha biglake hive databases update - updates a BigLake Hive
        database

SYNOPSIS
    gcloud alpha biglake hive databases update (DATABASE : --catalog=CATALOG)
        [--description=DESCRIPTION] [--location-uri=LOCATION_URI]
        [--parameters=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud biglake hive databases create` | `DATABASE` | POSITIONAL ARGUMENTS | ID of the hive\_database or fully qualified identifier for the hive\_database. |
| `gcloud biglake hive databases create` | `--catalog=CATALOG` | POSITIONAL ARGUMENTS | Name of the Hive catalog to use. |
| `gcloud biglake hive databases create` | `--description=DESCRIPTION` | FLAGS | Description of the Hive database. |
| `gcloud biglake hive databases create` | `--location-uri=LOCATION_URI` | FLAGS | The Cloud Storage location path where the database data will be stored. |
| `gcloud biglake hive databases create` | `--parameters=[KEY=VALUE,...]` | FLAGS | Additional parameters associated with the database. |
| `gcloud biglake hive databases delete` | `DATABASE` | POSITIONAL ARGUMENTS | ID of the hive\_database or fully qualified identifier for the hive\_database. |
| `gcloud biglake hive databases delete` | `--catalog=CATALOG` | POSITIONAL ARGUMENTS | Name of the Hive catalog to use. |
| `gcloud biglake hive databases describe` | `DATABASE` | POSITIONAL ARGUMENTS | ID of the hive\_database or fully qualified identifier for the hive\_database. |
| `gcloud biglake hive databases describe` | `--catalog=CATALOG` | POSITIONAL ARGUMENTS | Name of the Hive catalog to use. |
| `gcloud biglake hive databases get-iam-policy` | `DATABASE` | POSITIONAL ARGUMENTS | ID of the database or fully qualified identifier for the database. |
| `gcloud biglake hive databases get-iam-policy` | `--catalog=CATALOG` | POSITIONAL ARGUMENTS | The Hive Catalog for the resource. |
| `gcloud biglake hive databases get-iam-policy` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud biglake hive databases get-iam-policy` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud biglake hive databases get-iam-policy` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud biglake hive databases get-iam-policy` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud biglake hive databases list` | `--catalog=CATALOG` | REQUIRED FLAGS | ID of the hive\_catalog or fully qualified identifier for the hive\_catalog. |
| `gcloud biglake hive databases list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud biglake hive databases list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud biglake hive databases list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud biglake hive databases list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud biglake hive databases list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud biglake hive databases set-iam-policy` | `DATABASE` | POSITIONAL ARGUMENTS | ID of the database or fully qualified identifier for the database. |
| `gcloud biglake hive databases set-iam-policy` | `--catalog=CATALOG` | POSITIONAL ARGUMENTS | The Hive Catalog for the resource. |
| `gcloud biglake hive databases set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |
| `gcloud biglake hive databases update` | `DATABASE` | POSITIONAL ARGUMENTS | ID of the hive\_database or fully qualified identifier for the hive\_database. |
| `gcloud biglake hive databases update` | `--catalog=CATALOG` | POSITIONAL ARGUMENTS | Name of the Hive catalog to use. |
| `gcloud biglake hive databases update` | `--description=DESCRIPTION` | FLAGS | The description of the Hive database. |
| `gcloud biglake hive databases update` | `--location-uri=LOCATION_URI` | FLAGS | The Cloud Storage location path where the database exists. |
| `gcloud biglake hive databases update` | `--parameters=[KEY=VALUE,...]` | FLAGS | Additional parameters associated with the Hive database. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`CATALOG_ID`, `DATABASE_ID`), also in their descriptions.
- Corrected from the official docs (IAM policy examples): the `get-iam-policy` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` / `get-iam-policy` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/biglake/hive/databases (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
