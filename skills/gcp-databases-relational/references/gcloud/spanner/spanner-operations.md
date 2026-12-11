---
source: https://docs.cloud.google.com/sdk/gcloud/reference/spanner/operations
---

# gcloud spanner operations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud spanner operations cancel

Adapted (not in the official docs): in this help text, the `cancel` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud spanner operations cancel - cancel a Cloud Spanner operation

SYNOPSIS
    gcloud spanner operations cancel OPERATION-ID
        (--instance=INSTANCE | --instance-config=INSTANCE_CONFIG)
        [--backup=BACKUP] [--database=DATABASE]
        [--instance-partition=INSTANCE_PARTITION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Cancel a Cloud Spanner operation.

EXAMPLES
    To cancel an instance operation with ID auto_12345, run:

        $ gcloud spanner operations cancel _auto_12345 \
            --instance=INSTANCE_ID \
            --project=PROJECT_ID

    To cancel a database operation with ID auto_12345, run:

        $ gcloud spanner operations cancel _auto_12345 \
            --instance=INSTANCE_ID --database=my-database-id \
            --project=PROJECT_ID

    To cancel a backup operation with ID auto_12345, run:

        $ gcloud spanner operations cancel _auto_12345 \
            --instance=INSTANCE_ID --backup=my-backup-id \
            --project=PROJECT_ID

    To cancel an instance partition operation with ID auto_12345, run:

        $ gcloud spanner operations cancel auto_12345 \
            --instance=INSTANCE_ID --instance-partition=my-partition-id \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     OPERATION-ID
        ID of the operation

REQUIRED FLAGS
     Exactly one of these must be specified:

       --instance=INSTANCE
          The ID of the instance the operation is executing on.

       --instance-config=INSTANCE_CONFIG
          The ID of the instance configuration the operation is executing on.

OPTIONAL FLAGS
     --backup=BACKUP
        For a backup operation, the name of the backup the operation is
        executing on.

     --database=DATABASE
        For a database operation, the name of the database the operation is
        executing on.

     --instance-partition=INSTANCE_PARTITION
        For an instance partition operation, the name of the instance partition
        the operation is executing on.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha spanner operations cancel

        $ gcloud beta spanner operations cancel
```

### gcloud spanner operations describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud spanner operations describe - describe a Cloud Spanner operation

SYNOPSIS
    gcloud spanner operations describe OPERATION-ID
        (--instance=INSTANCE | --instance-config=INSTANCE_CONFIG)
        [--backup=BACKUP] [--database=DATABASE]
        [--instance-partition=INSTANCE_PARTITION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a Cloud Spanner operation.

EXAMPLES
    To describe a Cloud Spanner instance operation, run:

        $ gcloud spanner operations describe _auto_12345 \
            --instance=INSTANCE_ID \
            --project=PROJECT_ID

    To describe a Cloud Spanner database operation, run:

        $ gcloud spanner operations describe _auto_12345 \
            --instance=INSTANCE_ID --database=my-database-id \
            --project=PROJECT_ID

    To describe a Cloud Spanner backup operation, run:

        $ gcloud spanner operations describe _auto_12345 \
            --instance=INSTANCE_ID --backup=my-backup-id \
            --project=PROJECT_ID

    To describe an instance partition operation, run:

        $ gcloud spanner operations describe _auto_12345 \
            --instance=INSTANCE_ID --instance-partition=my-partition-id \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     OPERATION-ID
        ID of the operation

REQUIRED FLAGS
     Exactly one of these must be specified:

       --instance=INSTANCE
          The ID of the instance the operation is executing on.

       --instance-config=INSTANCE_CONFIG
          The ID of the instance configuration the operation is executing on.

OPTIONAL FLAGS
     --backup=BACKUP
        For a backup operation, the name of the backup the operation is
        executing on.

     --database=DATABASE
        For a database operation, the name of the database the operation is
        executing on.

     --instance-partition=INSTANCE_PARTITION
        For an instance partition operation, the name of the instance partition
        the operation is executing on.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha spanner operations describe

        $ gcloud beta spanner operations describe
```

### gcloud spanner operations list

```text
NAME
    gcloud spanner operations list - list the Cloud Spanner operations

SYNOPSIS
    gcloud spanner operations list
        (--instance=INSTANCE | --instance-config=INSTANCE_CONFIG)
        [--backup=BACKUP] [--database=DATABASE]
        [--instance-partition=INSTANCE_PARTITION] [--type=TYPE]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List the Cloud Spanner operations.

EXAMPLES
    To list Cloud Spanner instance operations for an instance, run:

        $ gcloud spanner operations list --instance=my-instance-id \
            --type=INSTANCE

    To list Cloud Spanner backup operations for an instance, run:

        $ gcloud spanner operations list --instance=my-instance-id \
            --type=BACKUP

    To list Cloud Spanner database operations for an instance, run:

        $ gcloud spanner operations list --instance=my-instance-id \
            --type=DATABASE

    To list Cloud Spanner database operations for a database, run:

        $ gcloud spanner operations list --instance=my-instance-id \
            --database=my-database-id --type=DATABASE

    To list Cloud Spanner backup operations for a database, run:

        $ gcloud spanner operations list --instance=my-instance-id \
            --database=my-database-id --type=BACKUP

    To list Cloud Spanner backup operations for a backup, run:

        $ gcloud spanner operations list --instance=my-instance-id \
            --backup=my-backup-id --type=BACKUP

    To list instance partition operations for an instance partition, run:

        $ gcloud spanner operations list --instance=my-instance-id \
            --instance-partition=my-partition-id --type=INSTANCE_PARTITION

    To list instance partition operations for all instance partitions belonging
    to this instance, run:

        $ gcloud spanner operations list --instance=my-instance-id \
            --type=INSTANCE_PARTITION

REQUIRED FLAGS
     Exactly one of these must be specified:

       --instance=INSTANCE
          The ID of the instance the operation is executing on.

       --instance-config=INSTANCE_CONFIG
          The ID of the instance configuration the operation is executing on.

FLAGS
     --backup=BACKUP
        For backup operations, the name of the backup the operations are
        executing on.

     --database=DATABASE
        For database operations, the name of the database the operations are
        executing on.

     --instance-partition=INSTANCE_PARTITION
        For instance partition operations, the name of the instance partition
        the operation is executing on.

     --type=TYPE
        (optional) List only the operations of the given type. TYPE must be one
        of:

         BACKUP
            If only the instance is specified (--instance), returns all backup
            operations associated with backups in the instance. When a backup
            is specified (--backup), only the backup operations for the given
            backup are returned.
         DATABASE
            If only the instance is specified (--instance), returns all
            database operations associated with the databases in the instance.
            When a database is specified (--database), the command would return
            database operations for the given database.
         DATABASE_CHANGE_QUORUM
            Database change quorum operations are returned for all databases in
            the given instance (--instance only) or only those associated with
            the given database (--database).
         DATABASE_CREATE
            Database create operations are returned for all databases in the
            given instance (--instance only) or only those associated with the
            given database (--database)
         DATABASE_RESTORE
            Database restore operations are returned for all databases in the
            given instance (--instance only) or only those associated with the
            given database (--database)
         DATABASE_UPDATE_DDL
            Database update DDL operations are returned for all databases in
            the given instance (--instance only) or only those associated with
            the given database (--database)
         INSTANCE
            Returns instance operations for the given instance. Note,
            type=INSTANCE does not work with --database or --backup.
         INSTANCE_CONFIG_CREATE
            Instance configuration create operations are returned for the given
            instance configuration (--instance-config).
         INSTANCE_CONFIG_UPDATE
            Instance configuration update operations are returned for the given
            instance configuration (--instance-config).
         INSTANCE_PARTITION
            If only the instance is specified (--instance), returns all
            instance partition operations associated with instance partitions
            in the instance. When an instance partition is specified
            (--instance-partition), only the instance partition operations for
            the given instance partition are returned.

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

NOTES
    These variants are also available:

        $ gcloud alpha spanner operations list

        $ gcloud beta spanner operations list
```

### gcloud beta spanner operations cancel

```text
NAME
    gcloud beta spanner operations cancel - cancel a Cloud Spanner operation

SYNOPSIS
    gcloud beta spanner operations cancel OPERATION-ID
        (--instance=INSTANCE | --instance-config=INSTANCE_CONFIG)
        [--backup=BACKUP] [--database=DATABASE]
        [--instance-partition=INSTANCE_PARTITION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta spanner operations describe

```text
NAME
    gcloud beta spanner operations describe - describe a Cloud Spanner
        operation

SYNOPSIS
    gcloud beta spanner operations describe OPERATION-ID
        (--instance=INSTANCE | --instance-config=INSTANCE_CONFIG)
        [--backup=BACKUP] [--database=DATABASE]
        [--instance-partition=INSTANCE_PARTITION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta spanner operations list

```text
NAME
    gcloud beta spanner operations list - list the Cloud Spanner operations

SYNOPSIS
    gcloud beta spanner operations list
        (--instance=INSTANCE | --instance-config=INSTANCE_CONFIG)
        [--backup=BACKUP] [--database=DATABASE]
        [--instance-partition=INSTANCE_PARTITION] [--type=TYPE]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha spanner operations cancel

```text
NAME
    gcloud alpha spanner operations cancel - cancel a Cloud Spanner operation

SYNOPSIS
    gcloud alpha spanner operations cancel OPERATION-ID
        (--instance=INSTANCE | --instance-config=INSTANCE_CONFIG)
        [--backup=BACKUP] [--database=DATABASE]
        [--instance-partition=INSTANCE_PARTITION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha spanner operations describe

```text
NAME
    gcloud alpha spanner operations describe - describe a Cloud Spanner
        operation

SYNOPSIS
    gcloud alpha spanner operations describe OPERATION-ID
        (--instance=INSTANCE | --instance-config=INSTANCE_CONFIG)
        [--backup=BACKUP] [--database=DATABASE]
        [--instance-partition=INSTANCE_PARTITION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha spanner operations list

```text
NAME
    gcloud alpha spanner operations list - list the Cloud Spanner operations

SYNOPSIS
    gcloud alpha spanner operations list
        (--instance=INSTANCE | --instance-config=INSTANCE_CONFIG)
        [--backup=BACKUP] [--database=DATABASE]
        [--instance-partition=INSTANCE_PARTITION] [--type=TYPE]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud spanner operations cancel` | `OPERATION-ID` | POSITIONAL ARGUMENTS | ID of the operation |
| `gcloud spanner operations cancel` | `--instance=INSTANCE` | REQUIRED FLAGS | The ID of the instance the operation is executing on. |
| `gcloud spanner operations cancel` | `--instance-config=INSTANCE_CONFIG` | REQUIRED FLAGS | The ID of the instance configuration the operation is executing on. |
| `gcloud spanner operations cancel` | `--backup=BACKUP` | OPTIONAL FLAGS | For a backup operation, the name of the backup the operation is executing on. |
| `gcloud spanner operations cancel` | `--database=DATABASE` | OPTIONAL FLAGS | For a database operation, the name of the database the operation is executing on. |
| `gcloud spanner operations cancel` | `--instance-partition=INSTANCE_PARTITION` | OPTIONAL FLAGS | For an instance partition operation, the name of the instance partition the operation is executing on. |
| `gcloud spanner operations describe` | `OPERATION-ID` | POSITIONAL ARGUMENTS | ID of the operation |
| `gcloud spanner operations describe` | `--instance=INSTANCE` | REQUIRED FLAGS | The ID of the instance the operation is executing on. |
| `gcloud spanner operations describe` | `--instance-config=INSTANCE_CONFIG` | REQUIRED FLAGS | The ID of the instance configuration the operation is executing on. |
| `gcloud spanner operations describe` | `--backup=BACKUP` | OPTIONAL FLAGS | For a backup operation, the name of the backup the operation is executing on. |
| `gcloud spanner operations describe` | `--database=DATABASE` | OPTIONAL FLAGS | For a database operation, the name of the database the operation is executing on. |
| `gcloud spanner operations describe` | `--instance-partition=INSTANCE_PARTITION` | OPTIONAL FLAGS | For an instance partition operation, the name of the instance partition the operation is executing on. |
| `gcloud spanner operations list` | `--instance=INSTANCE` | REQUIRED FLAGS | The ID of the instance the operation is executing on. |
| `gcloud spanner operations list` | `--instance-config=INSTANCE_CONFIG` | REQUIRED FLAGS | The ID of the instance configuration the operation is executing on. |
| `gcloud spanner operations list` | `--backup=BACKUP` | FLAGS | For backup operations, the name of the backup the operations are executing on. |
| `gcloud spanner operations list` | `--database=DATABASE` | FLAGS | For database operations, the name of the database the operations are executing on. |
| `gcloud spanner operations list` | `--instance-partition=INSTANCE_PARTITION` | FLAGS | For instance partition operations, the name of the instance partition the operation is executing on. |
| `gcloud spanner operations list` | `--type=TYPE` | FLAGS | (optional) List only the operations of the given type. |
| `gcloud spanner operations list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud spanner operations list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud spanner operations list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud spanner operations list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud spanner operations list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `cancel` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`INSTANCE_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/spanner/operations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
