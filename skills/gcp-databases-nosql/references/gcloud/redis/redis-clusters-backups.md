---
source: https://docs.cloud.google.com/sdk/gcloud/reference/redis/clusters/backups
---

# gcloud redis clusters backups

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud redis clusters backups delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`BACKUP_COLLECTION_ID`, `BACKUP_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud redis clusters backups delete - delete a Memorystore for Redis
        Cluster backup

SYNOPSIS
    gcloud redis clusters backups delete
        (BACKUP : --backup-collection=BACKUP_COLLECTION --region=REGION)
        [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Memorystore for Redis Cluster backup.

    This command can fail for the following reasons:
      o The backup specified does not exist.
      o The active account does not have permission to access the given
        backup.

EXAMPLES
    To delete a backup with the name BACKUP_ID under backup collection
    BACKUP_COLLECTION_ID in us-central1 region, run:

        $ gcloud redis clusters backups delete BACKUP_ID \
            --backup-collection=BACKUP_COLLECTION_ID --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Backup resource - Arguments and flags that specify the Redis backup you
     want to delete. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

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
          The name of the Redis cluster backup collection.

          To set the backup-collection attribute:
          + provide the argument backup on the command line with a fully
            specified name;
          + provide the argument --backup-collection on the command line.

       --region=REGION
          The name of the Redis region of the backup. Overrides the default
          redis/region property value for this command invocation.

          To set the region attribute:
          + provide the argument backup on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property redis/region.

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
    This command uses the redis/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/memorystore/docs/redis/

NOTES
    These variants are also available:

        $ gcloud alpha redis clusters backups delete

        $ gcloud beta redis clusters backups delete
```

### gcloud redis clusters backups describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`BACKUP_COLLECTION_ID`, `BACKUP_ID`), also in its description, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud redis clusters backups describe - show metadata for a Memorystore
        for Redis Cluster backup

SYNOPSIS
    gcloud redis clusters backups describe
        (BACKUP : --backup-collection=BACKUP_COLLECTION --region=REGION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Show metadata for a Memorystore for Redis Cluster backup.

    Displays all metadata associated with a backup given a valid backup name.

    This command can fail for the following reasons:
      o The backup specified does not exist.
      o The active account does not have permission to access the given
        backup.

EXAMPLES
    To display the metadata for a backup named BACKUP_ID, under BACKUP_COLLECTION_ID
    backup collection, in us-central1 region, run:

        $ gcloud redis clusters backups describe BACKUP_ID \
            --backup_collection=BACKUP_COLLECTION_ID --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Backup resource - Arguments and flags that specify the backup you want to
     describe. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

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
          The name of the Redis cluster backup collection.

          To set the backup-collection attribute:
          + provide the argument backup on the command line with a fully
            specified name;
          + provide the argument --backup-collection on the command line.

       --region=REGION
          The name of the Redis region of the backup. Overrides the default
          redis/region property value for this command invocation.

          To set the region attribute:
          + provide the argument backup on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property redis/region.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the redis/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/memorystore/docs/redis/

NOTES
    These variants are also available:

        $ gcloud alpha redis clusters backups describe

        $ gcloud beta redis clusters backups describe
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud redis clusters backups describe BACKUP_ID \
    --backup-collection=BACKUP_COLLECTION_ID \
    --region=us-central1 \
    --project=PROJECT_ID
```

### gcloud redis clusters backups export

Adapted (not in the official docs): in this help text, the `export` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`BACKUP_COLLECTION_ID`, `BACKUP_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud redis clusters backups export - export a Redis cluster backup to a
        Google Cloud Storage bucket

SYNOPSIS
    gcloud redis clusters backups export
        (BACKUP : --backup-collection=BACKUP_COLLECTION --region=REGION)
        --gcs-bucket=GCS_BUCKET [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command exports a Redis cluster backup to a Google Cloud Storage
    bucket. A new folder will be created in the bucket with the backup name.
    And the backup files will be stored in the folder.

EXAMPLES
    To export a backup with name BACKUP_ID under backup collection
    BACKUP_COLLECTION_ID in us-central region to my-bucket Google Cloud Storage
    bucket, run:

        $ gcloud redis clusters backups export BACKUP_ID \
            --backup-collection=BACKUP_COLLECTION_ID --region=us-central1 \
            --bucket-name=my-bucket \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Backup resource - Arguments and flags that specify the Redis backup you
     want to export. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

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
          The name of the Redis cluster backup collection.

          To set the backup-collection attribute:
          + provide the argument backup on the command line with a fully
            specified name;
          + provide the argument --backup-collection on the command line.

       --region=REGION
          The name of the Redis region of the backup. Overrides the default
          redis/region property value for this command invocation.

          To set the region attribute:
          + provide the argument backup on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property redis/region.

REQUIRED FLAGS
     --gcs-bucket=GCS_BUCKET
        The name of the Google Cloud Storage bucket to export the backup to.

OPTIONAL FLAGS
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
    This command uses the redis/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/memorystore/docs/redis/

NOTES
    These variants are also available:

        $ gcloud alpha redis clusters backups export

        $ gcloud beta redis clusters backups export
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud redis clusters backups export BACKUP_ID \
    --backup-collection=BACKUP_COLLECTION_ID \
    --region=us-central1 \
    --gcs-bucket=my-bucket \
    --project=PROJECT_ID
```

### gcloud redis clusters backups list

```text
NAME
    gcloud redis clusters backups list - list backups under a backup collection
        in a region

SYNOPSIS
    gcloud redis clusters backups list
        (--backup-collection=BACKUP_COLLECTION : --region=REGION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List backups under a backup collection in a region.

    To specify the maximum number of results, use the --limit flag.

EXAMPLES
    To list up to 5 backups in the us-central1 region, run:

        $ gcloud redis clusters backups list \
            --backup-collection=my-collection --region=us-central1 --limit=5

REQUIRED FLAGS
     Backup collection resource - The backup collection of the backups to
     display. The arguments in this group can be used to specify the attributes
     of this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument --backup-collection on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --backup-collection=BACKUP_COLLECTION
          ID of the backup collection or fully qualified identifier for the
          backup collection.

          To set the backup-collection attribute:
          + provide the argument --backup-collection on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --region=REGION
          The name of the Redis region of the backup collection. Overrides the
          default redis/region property value for this command invocation.

          To set the region attribute:
          + provide the argument --backup-collection on the command line with
            a fully specified name;
          + provide the argument --region on the command line;
          + set the property redis/region.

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
    This command uses the redis/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/memorystore/docs/redis/

NOTES
    These variants are also available:

        $ gcloud alpha redis clusters backups list

        $ gcloud beta redis clusters backups list
```

### gcloud beta redis clusters backups delete

```text
NAME
    gcloud beta redis clusters backups delete - delete a Memorystore for Redis
        Cluster backup

SYNOPSIS
    gcloud beta redis clusters backups delete
        (BACKUP : --backup-collection=BACKUP_COLLECTION --region=REGION)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta redis clusters backups describe

```text
NAME
    gcloud beta redis clusters backups describe - show metadata for a
        Memorystore for Redis Cluster backup

SYNOPSIS
    gcloud beta redis clusters backups describe
        (BACKUP : --backup-collection=BACKUP_COLLECTION --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta redis clusters backups export

```text
NAME
    gcloud beta redis clusters backups export - export a Redis cluster backup
        to a Google Cloud Storage bucket

SYNOPSIS
    gcloud beta redis clusters backups export
        (BACKUP : --backup-collection=BACKUP_COLLECTION --region=REGION)
        --gcs-bucket=GCS_BUCKET [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta redis clusters backups list

```text
NAME
    gcloud beta redis clusters backups list - list backups under a backup
        collection in a region

SYNOPSIS
    gcloud beta redis clusters backups list
        (--backup-collection=BACKUP_COLLECTION : --region=REGION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha redis clusters backups delete

```text
NAME
    gcloud alpha redis clusters backups delete - delete a Memorystore for Redis
        Cluster backup

SYNOPSIS
    gcloud alpha redis clusters backups delete
        (BACKUP : --backup-collection=BACKUP_COLLECTION --region=REGION)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha redis clusters backups describe

```text
NAME
    gcloud alpha redis clusters backups describe - show metadata for a
        Memorystore for Redis Cluster backup

SYNOPSIS
    gcloud alpha redis clusters backups describe
        (BACKUP : --backup-collection=BACKUP_COLLECTION --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha redis clusters backups export

```text
NAME
    gcloud alpha redis clusters backups export - export a Redis cluster backup
        to a Google Cloud Storage bucket

SYNOPSIS
    gcloud alpha redis clusters backups export
        (BACKUP : --backup-collection=BACKUP_COLLECTION --region=REGION)
        --gcs-bucket=GCS_BUCKET [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha redis clusters backups list

```text
NAME
    gcloud alpha redis clusters backups list - list backups under a backup
        collection in a region

SYNOPSIS
    gcloud alpha redis clusters backups list
        (--backup-collection=BACKUP_COLLECTION : --region=REGION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud redis clusters backups delete` | `BACKUP` | POSITIONAL ARGUMENTS | ID of the backup or fully qualified identifier for the backup. |
| `gcloud redis clusters backups delete` | `--backup-collection=BACKUP_COLLECTION` | POSITIONAL ARGUMENTS | The name of the Redis cluster backup collection. |
| `gcloud redis clusters backups delete` | `--region=REGION` | POSITIONAL ARGUMENTS | The name of the Redis region of the backup. |
| `gcloud redis clusters backups delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud redis clusters backups describe` | `BACKUP` | POSITIONAL ARGUMENTS | ID of the backup or fully qualified identifier for the backup. |
| `gcloud redis clusters backups describe` | `--backup-collection=BACKUP_COLLECTION` | POSITIONAL ARGUMENTS | The name of the Redis cluster backup collection. |
| `gcloud redis clusters backups describe` | `--region=REGION` | POSITIONAL ARGUMENTS | The name of the Redis region of the backup. |
| `gcloud redis clusters backups export` | `BACKUP` | POSITIONAL ARGUMENTS | ID of the backup or fully qualified identifier for the backup. |
| `gcloud redis clusters backups export` | `--backup-collection=BACKUP_COLLECTION` | POSITIONAL ARGUMENTS | The name of the Redis cluster backup collection. |
| `gcloud redis clusters backups export` | `--region=REGION` | POSITIONAL ARGUMENTS | The name of the Redis region of the backup. |
| `gcloud redis clusters backups export` | `--gcs-bucket=GCS_BUCKET` | REQUIRED FLAGS | The name of the Google Cloud Storage bucket to export the backup to. |
| `gcloud redis clusters backups export` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud redis clusters backups list` | `--backup-collection=BACKUP_COLLECTION` | REQUIRED FLAGS | ID of the backup collection or fully qualified identifier for the backup collection. |
| `gcloud redis clusters backups list` | `--region=REGION` | REQUIRED FLAGS | The name of the Redis region of the backup collection. |
| `gcloud redis clusters backups list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud redis clusters backups list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud redis clusters backups list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud redis clusters backups list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud redis clusters backups list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` / `export` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`BACKUP_COLLECTION_ID`, `BACKUP_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): `--backup_collection` in the example is corrected to `--backup-collection`, the flag defined in the SYNOPSIS (gcloud 593.0.0 rejects the underscore spelling as an unrecognized argument).
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `export` example passes `--bucket-name=my-bucket`, which is not a flag of this command (gcloud 593.0.0 rejects it as an unrecognized argument); the SYNOPSIS flag is `--gcs-bucket`.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/redis/clusters/backups (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
