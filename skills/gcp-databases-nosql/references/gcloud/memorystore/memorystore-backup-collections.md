---
source: https://docs.cloud.google.com/sdk/gcloud/reference/memorystore/backup-collections
---

# gcloud memorystore backup-collections

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud memorystore backup-collections backups delete

Adapted (not in the official docs): in this help text, the `gcloud memorystore backup-collections backups delete` example adds the arguments that the SYNOPSIS requires (`BACKUP --backup-collection=BACKUP_COLLECTION --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud memorystore backup-collections backups delete - delete backups

SYNOPSIS
    gcloud memorystore backup-collections backups delete
        (BACKUP : --backup-collection=BACKUP_COLLECTION --location=LOCATION)
        [--async] [--request-id=REQUEST_ID] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a backup

EXAMPLES
    To delete the backup, run:

        $ gcloud memorystore backup-collections backups delete BACKUP --backup-collection=BACKUP_COLLECTION --location=LOCATION --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Backup resource - Instance backup resource name using the form:
     projects/{project_id}/locations/{location_id}/backupCollections/{backup_collection_id}/backups/{backup_id}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument backup on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       BACKUP
          ID of the backup or fully qualified identifier for the backup.

          To set the backup attribute:
          + provide the argument backup on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --backup-collection=BACKUP_COLLECTION
          The backupCollection id of the backup resource.

          To set the backup-collection attribute:
          + provide the argument backup on the command line with a fully
            specified name;
          + provide the argument --backup-collection on the command line.

       --location=LOCATION
          The location id of the backup resource.

          To set the location attribute:
          + provide the argument backup on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --request-id=REQUEST_ID
        Idempotent request UUID.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the memorystore/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/memorystore/

NOTES
    These variants are also available:

        $ gcloud alpha memorystore backup-collections backups delete

        $ gcloud beta memorystore backup-collections backups delete
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud memorystore backup-collections backups delete BACKUP_ID \
    --backup-collection=BACKUP_COLLECTION_ID \
    --location=us-central1 \
    --project=PROJECT_ID
```

### gcloud memorystore backup-collections backups describe

Adapted (not in the official docs): in this help text, the `gcloud memorystore backup-collections backups describe` example adds the arguments that the SYNOPSIS requires (`BACKUP --backup-collection=BACKUP_COLLECTION --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud memorystore backup-collections backups describe - describe backups

SYNOPSIS
    gcloud memorystore backup-collections backups describe
        (BACKUP : --backup-collection=BACKUP_COLLECTION --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a backup

EXAMPLES
    To describe the backup, run:

        $ gcloud memorystore backup-collections backups describe BACKUP --backup-collection=BACKUP_COLLECTION --location=LOCATION --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Backup resource - Instance backup resource name using the form:
     projects/{project_id}/locations/{location_id}/backupCollections/{backup_collection_id}/backups/{backup_id}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument backup on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       BACKUP
          ID of the backup or fully qualified identifier for the backup.

          To set the backup attribute:
          + provide the argument backup on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --backup-collection=BACKUP_COLLECTION
          The backupCollection id of the backup resource.

          To set the backup-collection attribute:
          + provide the argument backup on the command line with a fully
            specified name;
          + provide the argument --backup-collection on the command line.

       --location=LOCATION
          The location id of the backup resource.

          To set the location attribute:
          + provide the argument backup on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the memorystore/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/memorystore/

NOTES
    These variants are also available:

        $ gcloud alpha memorystore backup-collections backups describe

        $ gcloud beta memorystore backup-collections backups describe
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud memorystore backup-collections backups describe BACKUP_ID \
    --backup-collection=BACKUP_COLLECTION_ID \
    --location=us-central1 \
    --project=PROJECT_ID
```

### gcloud memorystore backup-collections backups export

Adapted (not in the official docs): in this help text, the `gcloud memorystore backup-collections backups export` example adds the arguments that the SYNOPSIS requires (`BACKUP --backup-collection=BACKUP_COLLECTION --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud memorystore backup-collections backups export - export backups

SYNOPSIS
    gcloud memorystore backup-collections backups export
        (BACKUP : --backup-collection=BACKUP_COLLECTION --location=LOCATION)
        [--async] [--gcs-bucket=GCS_BUCKET] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    export backups

EXAMPLES
    To export all backups, run:

        $ gcloud memorystore backup-collections backups export BACKUP --backup-collection=BACKUP_COLLECTION --location=LOCATION --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Backup resource - Instance backup resource name using the form:
     projects/{project_id}/locations/{location_id}/backupCollections/{backup_collection_id}/backups/{backup_id}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument backup on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       BACKUP
          ID of the backup or fully qualified identifier for the backup.

          To set the backup attribute:
          + provide the argument backup on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --backup-collection=BACKUP_COLLECTION
          The backupCollection id of the backup resource.

          To set the backup-collection attribute:
          + provide the argument backup on the command line with a fully
            specified name;
          + provide the argument --backup-collection on the command line.

       --location=LOCATION
          The location id of the backup resource.

          To set the location attribute:
          + provide the argument backup on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --gcs-bucket=GCS_BUCKET
        Google Cloud Storage bucket, like "my-bucket".

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the memorystore/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/memorystore/

NOTES
    These variants are also available:

        $ gcloud alpha memorystore backup-collections backups export

        $ gcloud beta memorystore backup-collections backups export
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud memorystore backup-collections backups export BACKUP_ID \
    --backup-collection=BACKUP_COLLECTION_ID \
    --location=us-central1 \
    --gcs-bucket=GCS_BUCKET \
    --project=PROJECT_ID
```

### gcloud memorystore backup-collections backups list

Adapted (not in the official docs): in this help text, the `gcloud memorystore backup-collections backups list` example adds the arguments that the SYNOPSIS requires (`--backup-collection=BACKUP_COLLECTION --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud memorystore backup-collections backups list - list backups

SYNOPSIS
    gcloud memorystore backup-collections backups list
        (--backup-collection=BACKUP_COLLECTION : --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List backups

EXAMPLES
    To list all backups, run:

        $ gcloud memorystore backup-collections backups list --backup-collection=BACKUP_COLLECTION --location=LOCATION --project=PROJECT_ID

REQUIRED FLAGS
     BackupCollection resource - The resource name of the backupCollection
     using the form:
     projects/{project_id}/locations/{location_id}/backupCollections/{backup_collection_id}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --backup-collection on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --backup-collection=BACKUP_COLLECTION
          ID of the backupCollection or fully qualified identifier for the
          backupCollection.

          To set the backup-collection attribute:
          + provide the argument --backup-collection on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          The location id of the backupCollection resource.

          To set the location attribute:
          + provide the argument --backup-collection on the command line with
            a fully specified name;
          + provide the argument --location on the command line.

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
    This command uses the memorystore/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/memorystore/

NOTES
    These variants are also available:

        $ gcloud alpha memorystore backup-collections backups list

        $ gcloud beta memorystore backup-collections backups list
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud memorystore backup-collections backups list \
    --backup-collection=my-backup-collection \
    --location=us-central1
```

### gcloud memorystore backup-collections describe

Adapted (not in the official docs): in this help text, the `gcloud memorystore backup-collections describe` example adds the arguments that the SYNOPSIS requires (`BACKUP_COLLECTION --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud memorystore backup-collections describe - describe backupCollections

SYNOPSIS
    gcloud memorystore backup-collections describe
        (BACKUP_COLLECTION : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a backupCollection

EXAMPLES
    To describe the backupCollection, run:

        $ gcloud memorystore backup-collections describe BACKUP_COLLECTION --location=LOCATION --project=PROJECT_ID

POSITIONAL ARGUMENTS
     BackupCollection resource - Instance backupCollection resource name using
     the form:
     projects/{project_id}/locations/{location_id}/backupCollections/{backup_collection_id}
     where location_id refers to a Google Cloud region. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument backup_collection on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       BACKUP_COLLECTION
          ID of the backupCollection or fully qualified identifier for the
          backupCollection.

          To set the backup_collection attribute:
          + provide the argument backup_collection on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the backupCollection resource.

          To set the location attribute:
          + provide the argument backup_collection on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the memorystore/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/memorystore/

NOTES
    These variants are also available:

        $ gcloud alpha memorystore backup-collections describe

        $ gcloud beta memorystore backup-collections describe
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud memorystore backup-collections describe my-backup-collection \
    --location=us-central1
```

### gcloud memorystore backup-collections list

Adapted (not in the official docs): in this help text, the `gcloud memorystore backup-collections list` example adds the arguments that the SYNOPSIS requires (`--location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud memorystore backup-collections list - list backupCollections

SYNOPSIS
    gcloud memorystore backup-collections list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List backupCollections

EXAMPLES
    To list all backupCollections, run:

        $ gcloud memorystore backup-collections list --location=LOCATION --project=PROJECT_ID

REQUIRED FLAGS
     Location resource - The resource name of the backupCollection location
     using the form: projects/{project_id}/locations/{location_id} where
     location_id refers to a Google Cloud region. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --location=LOCATION
          ID of the location or fully qualified identifier for the location.

          To set the location attribute:
          + provide the argument --location on the command line.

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
    This command uses the memorystore/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/memorystore/

NOTES
    These variants are also available:

        $ gcloud alpha memorystore backup-collections list

        $ gcloud beta memorystore backup-collections list
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud memorystore backup-collections list \
    --location=us-central1
```

### gcloud beta memorystore backup-collections backups delete

```text
NAME
    gcloud beta memorystore backup-collections backups delete - delete backups

SYNOPSIS
    gcloud beta memorystore backup-collections backups delete
        (BACKUP : --backup-collection=BACKUP_COLLECTION --location=LOCATION)
        [--async] [--request-id=REQUEST_ID] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta memorystore backup-collections backups describe

```text
NAME
    gcloud beta memorystore backup-collections backups describe - describe
        backups

SYNOPSIS
    gcloud beta memorystore backup-collections backups describe
        (BACKUP : --backup-collection=BACKUP_COLLECTION --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta memorystore backup-collections backups export

```text
NAME
    gcloud beta memorystore backup-collections backups export - export backups

SYNOPSIS
    gcloud beta memorystore backup-collections backups export
        (BACKUP : --backup-collection=BACKUP_COLLECTION --location=LOCATION)
        [--async] [--gcs-bucket=GCS_BUCKET] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta memorystore backup-collections backups list

```text
NAME
    gcloud beta memorystore backup-collections backups list - list backups

SYNOPSIS
    gcloud beta memorystore backup-collections backups list
        (--backup-collection=BACKUP_COLLECTION : --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta memorystore backup-collections describe

```text
NAME
    gcloud beta memorystore backup-collections describe - describe
        backupCollections

SYNOPSIS
    gcloud beta memorystore backup-collections describe
        (BACKUP_COLLECTION : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta memorystore backup-collections list

```text
NAME
    gcloud beta memorystore backup-collections list - list backupCollections

SYNOPSIS
    gcloud beta memorystore backup-collections list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha memorystore backup-collections backups delete

```text
NAME
    gcloud alpha memorystore backup-collections backups delete - delete backups

SYNOPSIS
    gcloud alpha memorystore backup-collections backups delete
        (BACKUP : --backup-collection=BACKUP_COLLECTION --location=LOCATION)
        [--async] [--request-id=REQUEST_ID] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha memorystore backup-collections backups describe

```text
NAME
    gcloud alpha memorystore backup-collections backups describe - describe
        backups

SYNOPSIS
    gcloud alpha memorystore backup-collections backups describe
        (BACKUP : --backup-collection=BACKUP_COLLECTION --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha memorystore backup-collections backups export

```text
NAME
    gcloud alpha memorystore backup-collections backups export - export backups

SYNOPSIS
    gcloud alpha memorystore backup-collections backups export
        (BACKUP : --backup-collection=BACKUP_COLLECTION --location=LOCATION)
        [--async] [--gcs-bucket=GCS_BUCKET] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha memorystore backup-collections backups list

```text
NAME
    gcloud alpha memorystore backup-collections backups list - list backups

SYNOPSIS
    gcloud alpha memorystore backup-collections backups list
        (--backup-collection=BACKUP_COLLECTION : --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha memorystore backup-collections describe

```text
NAME
    gcloud alpha memorystore backup-collections describe - describe
        backupCollections

SYNOPSIS
    gcloud alpha memorystore backup-collections describe
        (BACKUP_COLLECTION : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha memorystore backup-collections list

```text
NAME
    gcloud alpha memorystore backup-collections list - list backupCollections

SYNOPSIS
    gcloud alpha memorystore backup-collections list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud memorystore backup-collections backups delete` | `BACKUP` | POSITIONAL ARGUMENTS | ID of the backup or fully qualified identifier for the backup. |
| `gcloud memorystore backup-collections backups delete` | `--backup-collection=BACKUP_COLLECTION` | POSITIONAL ARGUMENTS | The backupCollection id of the backup resource. |
| `gcloud memorystore backup-collections backups delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the backup resource. |
| `gcloud memorystore backup-collections backups delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud memorystore backup-collections backups delete` | `--request-id=REQUEST_ID` | FLAGS | Idempotent request UUID. |
| `gcloud memorystore backup-collections backups describe` | `BACKUP` | POSITIONAL ARGUMENTS | ID of the backup or fully qualified identifier for the backup. |
| `gcloud memorystore backup-collections backups describe` | `--backup-collection=BACKUP_COLLECTION` | POSITIONAL ARGUMENTS | The backupCollection id of the backup resource. |
| `gcloud memorystore backup-collections backups describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the backup resource. |
| `gcloud memorystore backup-collections backups export` | `BACKUP` | POSITIONAL ARGUMENTS | ID of the backup or fully qualified identifier for the backup. |
| `gcloud memorystore backup-collections backups export` | `--backup-collection=BACKUP_COLLECTION` | POSITIONAL ARGUMENTS | The backupCollection id of the backup resource. |
| `gcloud memorystore backup-collections backups export` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the backup resource. |
| `gcloud memorystore backup-collections backups export` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud memorystore backup-collections backups export` | `--gcs-bucket=GCS_BUCKET` | FLAGS | Google Cloud Storage bucket, like "my-bucket". |
| `gcloud memorystore backup-collections backups list` | `--backup-collection=BACKUP_COLLECTION` | REQUIRED FLAGS | ID of the backupCollection or fully qualified identifier for the backupCollection. |
| `gcloud memorystore backup-collections backups list` | `--location=LOCATION` | REQUIRED FLAGS | The location id of the backupCollection resource. |
| `gcloud memorystore backup-collections backups list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud memorystore backup-collections backups list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud memorystore backup-collections backups list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud memorystore backup-collections backups list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud memorystore backup-collections backups list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud memorystore backup-collections describe` | `BACKUP_COLLECTION` | POSITIONAL ARGUMENTS | ID of the backupCollection or fully qualified identifier for the backupCollection. |
| `gcloud memorystore backup-collections describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the backupCollection resource. |
| `gcloud memorystore backup-collections list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud memorystore backup-collections list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud memorystore backup-collections list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud memorystore backup-collections list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud memorystore backup-collections list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud memorystore backup-collections list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` / `export` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`BACKUP_COLLECTION_ID`, `BACKUP_ID`; the `backups export` destination bucket `my-bucket` is `GCS_BUCKET`), also in their descriptions.
- Corrected from the official docs (examples that give only the command): the examples of `gcloud memorystore backup-collections backups delete` (added: `BACKUP --backup-collection=BACKUP_COLLECTION --location=LOCATION`); `gcloud memorystore backup-collections backups describe` (added: `BACKUP --backup-collection=BACKUP_COLLECTION --location=LOCATION`); `gcloud memorystore backup-collections backups export` (added: `BACKUP --backup-collection=BACKUP_COLLECTION --location=LOCATION`); `gcloud memorystore backup-collections backups list` (added: `--backup-collection=BACKUP_COLLECTION --location=LOCATION`); `gcloud memorystore backup-collections describe` (added: `BACKUP_COLLECTION --location=LOCATION`); `gcloud memorystore backup-collections list` (added: `--location=LOCATION`) in `gcloud help` give only the command, without the arguments that the SYNOPSIS requires; the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the examples give only the command, without the backup collection, backup and `--location` that the SYNOPSIS requires (gcloud 593.0.0: "Must be specified"); the runnable form adds sample values; `backups export` adds `--gcs-bucket` (the Cloud Storage bucket to export to).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them); the examples that gave only the command add the SYNOPSIS placeholders (see the Corrected line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/memorystore/backup-collections (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
