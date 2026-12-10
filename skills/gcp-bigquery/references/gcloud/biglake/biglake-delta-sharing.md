---
source: https://docs.cloud.google.com/sdk/gcloud/reference/biglake/delta-sharing
---

# gcloud biglake delta-sharing

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud biglake delta-sharing catalogs create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CRYPTO_KEY_ID`, `KEY_RING_ID`); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud biglake delta-sharing catalogs create - create a BigLake Delta
        Sharing catalog

SYNOPSIS
    gcloud biglake delta-sharing catalogs create CATALOG --location=LOCATION
        [--cross-cloud-cache=MODE] [--kms-key=KMS_KEY]
        [--refresh-interval=REFRESH_INTERVAL]
        [--service-directory-name=SERVICE_DIRECTORY_NAME]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a BigLake Delta Sharing catalog.

EXAMPLES
    To create a BigLake Delta Sharing catalog named my-catalog with CMEK
    encryption, run:

        $ gcloud biglake delta-sharing catalogs create my-catalog \
            --location=us-central1 \
            --kms-key=projects/PROJECT_ID/locations/us-central1/keyRings/KEY_RING_ID/cryptoKeys/CRYPTO_KEY_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Catalog resource - The Delta Sharing catalog to create. This represents a
     Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument catalog on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CATALOG
          ID of the catalog or fully qualified identifier for the catalog.

          To set the catalog attribute:
          + provide the argument catalog on the command line.

REQUIRED FLAGS
     --location=LOCATION
        The location of the catalog.

OPTIONAL FLAGS
     --cross-cloud-cache=MODE
        Whether to enable caching of remote data on Google Cloud. This may
        result in data being temporarily persisted on Google Cloud. MODE must
        be one of: disabled, enabled.

     --kms-key=KMS_KEY
        Cloud KMS key name for encryption of resources in the catalog.

     --refresh-interval=REFRESH_INTERVAL
        The interval for refreshing metadata from the remote catalog (e.g. 300s
        or 5m).

     --service-directory-name=SERVICE_DIRECTORY_NAME
        The service directory resource name for private networking.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the biglake/delta_v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/bigquery/

NOTES
    This variant is also available:

        $ gcloud alpha biglake delta-sharing catalogs create
```

### gcloud biglake delta-sharing catalogs delete

```text
NAME
    gcloud biglake delta-sharing catalogs delete - delete a BigLake Delta
        Sharing catalog

SYNOPSIS
    gcloud biglake delta-sharing catalogs delete CATALOG [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a BigLake Delta Sharing catalog.

POSITIONAL ARGUMENTS
     Catalog resource - The Delta Sharing catalog to delete. This represents a
     Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument catalog on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CATALOG
          ID of the catalog or fully qualified identifier for the catalog.

          To set the catalog attribute:
          + provide the argument catalog on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the biglake/delta_v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/bigquery/

NOTES
    This variant is also available:

        $ gcloud alpha biglake delta-sharing catalogs delete
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud biglake delta-sharing catalogs delete CATALOG_ID \
    --project=PROJECT_ID
```

### gcloud biglake delta-sharing catalogs describe

```text
NAME
    gcloud biglake delta-sharing catalogs describe - describe a BigLake Delta
        Sharing catalog

SYNOPSIS
    gcloud biglake delta-sharing catalogs describe CATALOG
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a BigLake Delta Sharing catalog.

POSITIONAL ARGUMENTS
     Catalog resource - The Delta Sharing catalog to describe. This represents
     a Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument catalog on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CATALOG
          ID of the catalog or fully qualified identifier for the catalog.

          To set the catalog attribute:
          + provide the argument catalog on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the biglake/delta_v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/bigquery/

NOTES
    This variant is also available:

        $ gcloud alpha biglake delta-sharing catalogs describe
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud biglake delta-sharing catalogs describe CATALOG_ID \
    --project=PROJECT_ID
```

### gcloud biglake delta-sharing catalogs list

```text
NAME
    gcloud biglake delta-sharing catalogs list - list BigLake Delta Sharing
        catalogs

SYNOPSIS
    gcloud biglake delta-sharing catalogs list [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List BigLake Delta Sharing catalogs.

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

API REFERENCE
    This command uses the biglake/delta_v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/bigquery/

NOTES
    This variant is also available:

        $ gcloud alpha biglake delta-sharing catalogs list
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud biglake delta-sharing catalogs list \
    --project=PROJECT_ID
```

### gcloud biglake delta-sharing catalogs update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CATALOG_ID`, `CRYPTO_KEY_ID`, `KEY_RING_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud biglake delta-sharing catalogs update - update a BigLake Delta
        Sharing catalog

SYNOPSIS
    gcloud biglake delta-sharing catalogs update CATALOG
        [--connector-endpoint=CONNECTOR_ENDPOINT] [--cross-cloud-cache=MODE]
        [--invitation-code=INVITATION_CODE] [--invitation-url=INVITATION_URL]
        [--refresh-interval=REFRESH_INTERVAL]
        [--service-directory-name=SERVICE_DIRECTORY_NAME]
        [--clear-kms-key | --kms-key=KMS_KEY] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a BigLake Delta Sharing catalog.

EXAMPLES
    To update the Cloud KMS key of a BigLake Delta Sharing catalog named
    CATALOG_ID, run:

        $ gcloud biglake delta-sharing catalogs update CATALOG_ID \
            --kms-key=projects/PROJECT_ID/locations/us-central1/keyRings/KEY_RING_ID/cryptoKeys/CRYPTO_KEY_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Catalog resource - The Delta Sharing catalog to update. This represents a
     Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument catalog on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CATALOG
          ID of the catalog or fully qualified identifier for the catalog.

          To set the catalog attribute:
          + provide the argument catalog on the command line.

FLAGS
     --connector-endpoint=CONNECTOR_ENDPOINT
        The SAP BDC Connector Endpoint.

     --cross-cloud-cache=MODE
        Whether to enable caching of remote data on Google Cloud. This may
        result in data being temporarily persisted on Google Cloud. MODE must
        be one of: disabled, enabled.

     --invitation-code=INVITATION_CODE
        The SAP BDC Invitation Code.

     --invitation-url=INVITATION_URL
        The combined invitation URL containing both endpoint and code.

     --refresh-interval=REFRESH_INTERVAL
        The interval for refreshing metadata from the remote catalog (e.g. 300s
        or 5m).

     --service-directory-name=SERVICE_DIRECTORY_NAME
        The service directory resource name for private networking.

     At most one of these can be specified:

       --clear-kms-key
          Clear the Cloud KMS key for the catalog and revert to Google-managed
          encryption.

       --kms-key=KMS_KEY
          Cloud KMS key name for encryption of resources in the catalog.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the biglake/delta_v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/bigquery/

NOTES
    This variant is also available:

        $ gcloud alpha biglake delta-sharing catalogs update
```

### gcloud biglake delta-sharing schemas list

```text
NAME
    gcloud biglake delta-sharing schemas list - list BigLake Delta Sharing
        schemas

SYNOPSIS
    gcloud biglake delta-sharing schemas list
        (--share=SHARE : --catalog=CATALOG) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List BigLake Delta Sharing schemas.

REQUIRED FLAGS
     Share resource - The share to list schemas from. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument --share on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --share=SHARE
          ID of the share or fully qualified identifier for the share.

          To set the share attribute:
          + provide the argument --share on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --catalog=CATALOG
          The BigQuery catalog ID.

          To set the catalog attribute:
          + provide the argument --share on the command line with a fully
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

API REFERENCE
    This command uses the biglake/delta_v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/bigquery/

NOTES
    This variant is also available:

        $ gcloud alpha biglake delta-sharing schemas list
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud biglake delta-sharing schemas list \
    --share=SHARE \
    --catalog=CATALOG \
    --project=PROJECT_ID
```

### gcloud biglake delta-sharing shares list

```text
NAME
    gcloud biglake delta-sharing shares list - list BigLake Delta Sharing
        shares

SYNOPSIS
    gcloud biglake delta-sharing shares list --catalog=CATALOG
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List BigLake Delta Sharing shares.

REQUIRED FLAGS
     Catalog resource - The catalog to list shares from. This represents a
     Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument --catalog on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --catalog=CATALOG
          ID of the catalog or fully qualified identifier for the catalog.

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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the biglake/delta_v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/bigquery/

NOTES
    This variant is also available:

        $ gcloud alpha biglake delta-sharing shares list
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud biglake delta-sharing shares list \
    --catalog=CATALOG \
    --project=PROJECT_ID
```

### gcloud biglake delta-sharing tables list

```text
NAME
    gcloud biglake delta-sharing tables list - list BigLake Delta Sharing
        tables

SYNOPSIS
    gcloud biglake delta-sharing tables list
        (--schema=SCHEMA : --catalog=CATALOG --share=SHARE)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List BigLake Delta Sharing tables.

REQUIRED FLAGS
     Schema resource - The schema to list tables from. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument --schema on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --schema=SCHEMA
          ID of the schema or fully qualified identifier for the schema.

          To set the schema attribute:
          + provide the argument --schema on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --catalog=CATALOG
          The BigQuery catalog ID.

          To set the catalog attribute:
          + provide the argument --schema on the command line with a fully
            specified name;
          + provide the argument --catalog on the command line.

       --share=SHARE
          The share ID.

          To set the share attribute:
          + provide the argument --schema on the command line with a fully
            specified name;
          + provide the argument --share on the command line.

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

API REFERENCE
    This command uses the biglake/delta_v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/bigquery/

NOTES
    This variant is also available:

        $ gcloud alpha biglake delta-sharing tables list
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud biglake delta-sharing tables list \
    --schema=SCHEMA \
    --catalog=CATALOG \
    --share=SHARE \
    --project=PROJECT_ID
```

### gcloud alpha biglake delta-sharing catalogs create

```text
NAME
    gcloud alpha biglake delta-sharing catalogs create - create a BigLake Delta
        Sharing catalog

SYNOPSIS
    gcloud alpha biglake delta-sharing catalogs create CATALOG
        --location=LOCATION [--cross-cloud-cache=MODE] [--kms-key=KMS_KEY]
        [--refresh-interval=REFRESH_INTERVAL]
        [--service-directory-name=SERVICE_DIRECTORY_NAME]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha biglake delta-sharing catalogs delete

```text
NAME
    gcloud alpha biglake delta-sharing catalogs delete - delete a BigLake Delta
        Sharing catalog

SYNOPSIS
    gcloud alpha biglake delta-sharing catalogs delete CATALOG
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha biglake delta-sharing catalogs describe

```text
NAME
    gcloud alpha biglake delta-sharing catalogs describe - describe a BigLake
        Delta Sharing catalog

SYNOPSIS
    gcloud alpha biglake delta-sharing catalogs describe CATALOG
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha biglake delta-sharing catalogs list

```text
NAME
    gcloud alpha biglake delta-sharing catalogs list - list BigLake Delta
        Sharing catalogs

SYNOPSIS
    gcloud alpha biglake delta-sharing catalogs list [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha biglake delta-sharing catalogs update

```text
NAME
    gcloud alpha biglake delta-sharing catalogs update - update a BigLake Delta
        Sharing catalog

SYNOPSIS
    gcloud alpha biglake delta-sharing catalogs update CATALOG
        [--connector-endpoint=CONNECTOR_ENDPOINT] [--cross-cloud-cache=MODE]
        [--invitation-code=INVITATION_CODE] [--invitation-url=INVITATION_URL]
        [--refresh-interval=REFRESH_INTERVAL]
        [--service-directory-name=SERVICE_DIRECTORY_NAME]
        [--clear-kms-key | --kms-key=KMS_KEY] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha biglake delta-sharing schemas list

```text
NAME
    gcloud alpha biglake delta-sharing schemas list - list BigLake Delta
        Sharing schemas

SYNOPSIS
    gcloud alpha biglake delta-sharing schemas list
        (--share=SHARE : --catalog=CATALOG) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha biglake delta-sharing shares list

```text
NAME
    gcloud alpha biglake delta-sharing shares list - list BigLake Delta Sharing
        shares

SYNOPSIS
    gcloud alpha biglake delta-sharing shares list --catalog=CATALOG
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha biglake delta-sharing tables list

```text
NAME
    gcloud alpha biglake delta-sharing tables list - list BigLake Delta Sharing
        tables

SYNOPSIS
    gcloud alpha biglake delta-sharing tables list
        (--schema=SCHEMA : --catalog=CATALOG --share=SHARE)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud biglake delta-sharing catalogs create` | `CATALOG` | POSITIONAL ARGUMENTS | ID of the catalog or fully qualified identifier for the catalog. |
| `gcloud biglake delta-sharing catalogs create` | `--location=LOCATION` | REQUIRED FLAGS | The location of the catalog. |
| `gcloud biglake delta-sharing catalogs create` | `--cross-cloud-cache=MODE` | OPTIONAL FLAGS | Whether to enable caching of remote data on Google Cloud. |
| `gcloud biglake delta-sharing catalogs create` | `--kms-key=KMS_KEY` | OPTIONAL FLAGS | Cloud KMS key name for encryption of resources in the catalog. |
| `gcloud biglake delta-sharing catalogs create` | `--refresh-interval=REFRESH_INTERVAL` | OPTIONAL FLAGS | The interval for refreshing metadata from the remote catalog (e.g. 300s or 5m). |
| `gcloud biglake delta-sharing catalogs create` | `--service-directory-name=SERVICE_DIRECTORY_NAME` | OPTIONAL FLAGS | The service directory resource name for private networking. |
| `gcloud biglake delta-sharing catalogs delete` | `CATALOG` | POSITIONAL ARGUMENTS | ID of the catalog or fully qualified identifier for the catalog. |
| `gcloud biglake delta-sharing catalogs describe` | `CATALOG` | POSITIONAL ARGUMENTS | ID of the catalog or fully qualified identifier for the catalog. |
| `gcloud biglake delta-sharing catalogs list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud biglake delta-sharing catalogs list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud biglake delta-sharing catalogs list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud biglake delta-sharing catalogs list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud biglake delta-sharing catalogs update` | `CATALOG` | POSITIONAL ARGUMENTS | ID of the catalog or fully qualified identifier for the catalog. |
| `gcloud biglake delta-sharing catalogs update` | `--connector-endpoint=CONNECTOR_ENDPOINT` | FLAGS | The SAP BDC Connector Endpoint. |
| `gcloud biglake delta-sharing catalogs update` | `--cross-cloud-cache=MODE` | FLAGS | Whether to enable caching of remote data on Google Cloud. |
| `gcloud biglake delta-sharing catalogs update` | `--invitation-code=INVITATION_CODE` | FLAGS | The SAP BDC Invitation Code. |
| `gcloud biglake delta-sharing catalogs update` | `--invitation-url=INVITATION_URL` | FLAGS | The combined invitation URL containing both endpoint and code. |
| `gcloud biglake delta-sharing catalogs update` | `--refresh-interval=REFRESH_INTERVAL` | FLAGS | The interval for refreshing metadata from the remote catalog (e.g. 300s or 5m). |
| `gcloud biglake delta-sharing catalogs update` | `--service-directory-name=SERVICE_DIRECTORY_NAME` | FLAGS | The service directory resource name for private networking. |
| `gcloud biglake delta-sharing catalogs update` | `--clear-kms-key` | FLAGS | Clear the Cloud KMS key for the catalog and revert to Google-managed encryption. |
| `gcloud biglake delta-sharing catalogs update` | `--kms-key=KMS_KEY` | FLAGS | Cloud KMS key name for encryption of resources in the catalog. |
| `gcloud biglake delta-sharing schemas list` | `--share=SHARE` | REQUIRED FLAGS | ID of the share or fully qualified identifier for the share. |
| `gcloud biglake delta-sharing schemas list` | `--catalog=CATALOG` | REQUIRED FLAGS | The BigQuery catalog ID. |
| `gcloud biglake delta-sharing schemas list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud biglake delta-sharing schemas list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud biglake delta-sharing schemas list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud biglake delta-sharing schemas list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud biglake delta-sharing shares list` | `--catalog=CATALOG` | REQUIRED FLAGS | ID of the catalog or fully qualified identifier for the catalog. |
| `gcloud biglake delta-sharing shares list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud biglake delta-sharing shares list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud biglake delta-sharing shares list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud biglake delta-sharing shares list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud biglake delta-sharing tables list` | `--schema=SCHEMA` | REQUIRED FLAGS | ID of the schema or fully qualified identifier for the schema. |
| `gcloud biglake delta-sharing tables list` | `--catalog=CATALOG` | REQUIRED FLAGS | The BigQuery catalog ID. |
| `gcloud biglake delta-sharing tables list` | `--share=SHARE` | REQUIRED FLAGS | The share ID. |
| `gcloud biglake delta-sharing tables list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud biglake delta-sharing tables list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud biglake delta-sharing tables list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud biglake delta-sharing tables list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud biglake delta-sharing catalogs delete` / `gcloud biglake delta-sharing catalogs describe` / `gcloud biglake delta-sharing catalogs list` / `gcloud biglake delta-sharing schemas list` / `gcloud biglake delta-sharing shares list` / `gcloud biglake delta-sharing tables list` have no EXAMPLES in any release track on this page; this page adds a minimal example after each help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out. Before running `gcloud biglake delta-sharing catalogs delete`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`CATALOG_ID`, `CRYPTO_KEY_ID`, `KEY_RING_ID`), also in their descriptions.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/biglake/delta-sharing (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
