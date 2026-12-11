---
source: https://docs.cloud.google.com/sdk/gcloud/reference/firestore/backups
---

# gcloud firestore backups

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud firestore backups delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud firestore backups delete - deletes a Cloud Firestore backup

SYNOPSIS
    gcloud firestore backups delete --backup=BACKUP --location=LOCATION
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete cf9f748a-7980-4703-b1a1-d1ffff591db0 backup in us-east1.

        $ gcloud firestore backups delete --location=us-east1 \
          --backup=cf9f748a-7980-4703-b1a1-d1ffff591db0 \
          --project=PROJECT_ID

REQUIRED FLAGS
     --backup=BACKUP
        The backup to operate on.

        For example, to operate on backup cf9f748a-7980-4703-b1a1-d1ffff591db0:

            $ gcloud firestore backups delete \
                --backup='cf9f748a-7980-4703-b1a1-d1ffff591db0'

     --location=LOCATION
        The location to operate on. Available locations are listed at
        https://cloud.google.com/firestore/docs/locations.

        For example, to operate on location us-east1:

            $ gcloud firestore backups delete --location='us-east1'

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha firestore backups delete

        $ gcloud beta firestore backups delete
```

### gcloud firestore backups describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud firestore backups describe - retrieves information about a Cloud
        Firestore backup

SYNOPSIS
    gcloud firestore backups describe --backup=BACKUP --location=LOCATION
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To retrieve information about the cf9f748a-7980-4703-b1a1-d1ffff591db0
    backup in us-east1.

        $ gcloud firestore backups describe --location=us-east1 \
          --backup=cf9f748a-7980-4703-b1a1-d1ffff591db0 \
          --project=PROJECT_ID

REQUIRED FLAGS
     --backup=BACKUP
        The backup to operate on.

        For example, to operate on backup cf9f748a-7980-4703-b1a1-d1ffff591db0:

            $ gcloud firestore backups describe \
                --backup='cf9f748a-7980-4703-b1a1-d1ffff591db0'

     --location=LOCATION
        The location to operate on. Available locations are listed at
        https://cloud.google.com/firestore/docs/locations.

        For example, to operate on location us-east1:

            $ gcloud firestore backups describe --location='us-east1'

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha firestore backups describe

        $ gcloud beta firestore backups describe
```

### gcloud firestore backups list

```text
NAME
    gcloud firestore backups list - list backups available to Cloud Firestore

SYNOPSIS
    gcloud firestore backups list [--location=LOCATION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all backups in location us-east1.

        $ gcloud firestore backups list --location=us-east1 \
          --format="table(name, database, state)"

    To list all backups in all location.

        $ gcloud firestore backups list \
          --format="table(name, database, state)"

FLAGS
     --location=LOCATION
        The location to operate on. Available locations are listed at
        https://cloud.google.com/firestore/docs/locations.

        For example, to operate on location us-east1:

            $ gcloud firestore backups list --location='us-east1'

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

        $ gcloud alpha firestore backups list

        $ gcloud beta firestore backups list
```

### gcloud firestore backups schedules create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder, and adds `--day-of-week=DAY_OF_WEEK`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud firestore backups schedules create - creates a Cloud Firestore
        backup schedule

SYNOPSIS
    gcloud firestore backups schedules create --database=DATABASE
        --retention=RETENTION
        (--recurrence=RECURRENCE : --day-of-week=DAY_OF_WEEK)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a backup schedule with 7 days retention and daily recurrence
    under database testdb.

        $ gcloud firestore backups schedules create --database=testdb \
          --retention=7d --recurrence=daily \
          --project=PROJECT_ID \
          --day-of-week=DAY_OF_WEEK

    To create a backup schedule with 7 days retention and weekly recurrence on
    Monday under database testdb.

        $ gcloud firestore backups schedules create --database=testdb \
          --retention=7d --recurrence=weekly --day-of-week=MON \
          --project=PROJECT_ID

REQUIRED FLAGS
     --database=DATABASE
        The database to operate on.

        For example, to operate on database foo:

            $ gcloud firestore backups schedules create --database='foo'

     --retention=RETENTION
        The rention of the backup. At what relative time in the future,
        compared to the creation time of the backup should the backup be
        deleted, i.e. keep backups for 7 days.

        For example, to set retention as 7 days.

            $ gcloud firestore backups schedules create --retention=7d

     Recurrence settings of a backup schedule.

     This must be specified.

       --recurrence=RECURRENCE
          The recurrence settings of a backup schedule.

          Currently only daily and weekly backup schedules are supported.

          When a weekly backup schedule is created, day-of-week is needed.

          For example, to create a weekly backup schedule which creates backups
          on Monday.

              $ gcloud firestore backups schedules create --recurrence=weekly \
                  --day-of-week=MON

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --day-of-week=DAY_OF_WEEK
          The day of week (UTC time zone) of when backups are created.

              The available values are: `MON`, `TUE`, `WED`, `THU`, `FRI`, `SAT`,`SUN`.
              Values are case insensitive.

              This is required when creating a weekly backup schedule.

          DAY_OF_WEEK must be one of: SUN, MON, TUE, WED, THU, FRI, SAT.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha firestore backups schedules create

        $ gcloud beta firestore backups schedules create
```

### gcloud firestore backups schedules delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud firestore backups schedules delete - deletes a Cloud Firestore
        backup schedule

SYNOPSIS
    gcloud firestore backups schedules delete --backup-schedule=BACKUP_SCHEDULE
        --database=DATABASE [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete backup schedule 'cf9f748a-7980-4703-b1a1-d1ffff591db0' under
    database testdb.

        $ gcloud firestore backups schedules delete --database='testdb' \
          --backup-schedule='cf9f748a-7980-4703-b1a1-d1ffff591db0' \
          --project=PROJECT_ID

REQUIRED FLAGS
     --backup-schedule=BACKUP_SCHEDULE
        The backup schedule to operate on.

        For example, to operate on backup schedule
        091a49a0-223f-4c98-8c69-a284abbdb26b:

            $ gcloud firestore backups schedules delete \
                --backup-schedule='091a49a0-223f-4c98-8c69-a284abbdb26b'

     --database=DATABASE
        The database to operate on.

        For example, to operate on database foo:

            $ gcloud firestore backups schedules delete --database='foo'

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha firestore backups schedules delete

        $ gcloud beta firestore backups schedules delete
```

### gcloud firestore backups schedules describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud firestore backups schedules describe - describes a Cloud Firestore
        backup schedule

SYNOPSIS
    gcloud firestore backups schedules describe
        --backup-schedule=BACKUP_SCHEDULE --database=DATABASE
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe backup schedule 'cf9f748a-7980-4703-b1a1-d1ffff591db0' under
    database testdb.

        $ gcloud firestore backups schedules describe --database='testdb' \
          --backup-schedule='cf9f748a-7980-4703-b1a1-d1ffff591db0' \
          --project=PROJECT_ID

REQUIRED FLAGS
     --backup-schedule=BACKUP_SCHEDULE
        The backup schedule to operate on.

        For example, to operate on backup schedule
        091a49a0-223f-4c98-8c69-a284abbdb26b:

            $ gcloud firestore backups schedules describe \
                --backup-schedule='091a49a0-223f-4c98-8c69-a284abbdb26b'

     --database=DATABASE
        The database to operate on.

        For example, to operate on database foo:

            $ gcloud firestore backups schedules describe --database='foo'

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha firestore backups schedules describe

        $ gcloud beta firestore backups schedules describe
```

### gcloud firestore backups schedules list

```text
NAME
    gcloud firestore backups schedules list - lists backup schedules under a
        Cloud Firestore database

SYNOPSIS
    gcloud firestore backups schedules list --database=DATABASE
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all backup schedules under database testdb.

        $ gcloud firestore backups schedules list --database='testdb'

REQUIRED FLAGS
     --database=DATABASE
        The database to operate on.

        For example, to operate on database foo:

            $ gcloud firestore backups schedules list --database='foo'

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

        $ gcloud alpha firestore backups schedules list

        $ gcloud beta firestore backups schedules list
```

### gcloud firestore backups schedules update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud firestore backups schedules update - updates a Cloud Firestore
        backup schedule

SYNOPSIS
    gcloud firestore backups schedules update --backup-schedule=BACKUP_SCHEDULE
        --database=DATABASE [--retention=RETENTION] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update backup schedule 'cf9f748a-7980-4703-b1a1-d1ffff591db0' under
    database testdb to 7 days retention.

        $ gcloud firestore backups schedules update --database='testdb' \
          --backup-schedule='cf9f748a-7980-4703-b1a1-d1ffff591db0' \
          --retention='7d' \
          --project=PROJECT_ID

REQUIRED FLAGS
     --backup-schedule=BACKUP_SCHEDULE
        The backup schedule to operate on.

        For example, to operate on backup schedule
        091a49a0-223f-4c98-8c69-a284abbdb26b:

            $ gcloud firestore backups schedules update \
                --backup-schedule='091a49a0-223f-4c98-8c69-a284abbdb26b'

     --database=DATABASE
        The database to operate on.

        For example, to operate on database foo:

            $ gcloud firestore backups schedules update --database='foo'

OPTIONAL FLAGS
     --retention=RETENTION
        The rention of the backup. At what relative time in the future,
        compared to the creation time of the backup should the backup be
        deleted, i.e. keep backups for 7 days.

        For example, to set retention as 7 days.

            $ gcloud firestore backups schedules update --retention=7d

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha firestore backups schedules update

        $ gcloud beta firestore backups schedules update
```

### gcloud beta firestore backups delete

```text
NAME
    gcloud beta firestore backups delete - deletes a Cloud Firestore backup

SYNOPSIS
    gcloud beta firestore backups delete --backup=BACKUP --location=LOCATION
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta firestore backups describe

```text
NAME
    gcloud beta firestore backups describe - retrieves information about a
        Cloud Firestore backup

SYNOPSIS
    gcloud beta firestore backups describe --backup=BACKUP --location=LOCATION
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta firestore backups list

```text
NAME
    gcloud beta firestore backups list - list backups available to Cloud
        Firestore

SYNOPSIS
    gcloud beta firestore backups list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta firestore backups schedules create

```text
NAME
    gcloud beta firestore backups schedules create - creates a Cloud Firestore
        backup schedule

SYNOPSIS
    gcloud beta firestore backups schedules create --database=DATABASE
        --retention=RETENTION
        (--recurrence=RECURRENCE : --day-of-week=DAY_OF_WEEK)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta firestore backups schedules delete

```text
NAME
    gcloud beta firestore backups schedules delete - deletes a Cloud Firestore
        backup schedule

SYNOPSIS
    gcloud beta firestore backups schedules delete
        --backup-schedule=BACKUP_SCHEDULE --database=DATABASE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta firestore backups schedules describe

```text
NAME
    gcloud beta firestore backups schedules describe - describes a Cloud
        Firestore backup schedule

SYNOPSIS
    gcloud beta firestore backups schedules describe
        --backup-schedule=BACKUP_SCHEDULE --database=DATABASE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta firestore backups schedules list

```text
NAME
    gcloud beta firestore backups schedules list - lists backup schedules under
        a Cloud Firestore database

SYNOPSIS
    gcloud beta firestore backups schedules list --database=DATABASE
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta firestore backups schedules update

```text
NAME
    gcloud beta firestore backups schedules update - updates a Cloud Firestore
        backup schedule

SYNOPSIS
    gcloud beta firestore backups schedules update
        --backup-schedule=BACKUP_SCHEDULE --database=DATABASE
        [--retention=RETENTION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha firestore backups delete

```text
NAME
    gcloud alpha firestore backups delete - deletes a Cloud Firestore backup

SYNOPSIS
    gcloud alpha firestore backups delete --backup=BACKUP --location=LOCATION
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha firestore backups describe

```text
NAME
    gcloud alpha firestore backups describe - retrieves information about a
        Cloud Firestore backup

SYNOPSIS
    gcloud alpha firestore backups describe --backup=BACKUP --location=LOCATION
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha firestore backups list

```text
NAME
    gcloud alpha firestore backups list - list backups available to Cloud
        Firestore

SYNOPSIS
    gcloud alpha firestore backups list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha firestore backups schedules create

```text
NAME
    gcloud alpha firestore backups schedules create - creates a Cloud Firestore
        backup schedule

SYNOPSIS
    gcloud alpha firestore backups schedules create --database=DATABASE
        --retention=RETENTION
        (--recurrence=RECURRENCE : --day-of-week=DAY_OF_WEEK)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha firestore backups schedules delete

```text
NAME
    gcloud alpha firestore backups schedules delete - deletes a Cloud Firestore
        backup schedule

SYNOPSIS
    gcloud alpha firestore backups schedules delete
        --backup-schedule=BACKUP_SCHEDULE --database=DATABASE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha firestore backups schedules describe

```text
NAME
    gcloud alpha firestore backups schedules describe - describes a Cloud
        Firestore backup schedule

SYNOPSIS
    gcloud alpha firestore backups schedules describe
        --backup-schedule=BACKUP_SCHEDULE --database=DATABASE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha firestore backups schedules list

```text
NAME
    gcloud alpha firestore backups schedules list - lists backup schedules
        under a Cloud Firestore database

SYNOPSIS
    gcloud alpha firestore backups schedules list --database=DATABASE
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha firestore backups schedules update

```text
NAME
    gcloud alpha firestore backups schedules update - updates a Cloud Firestore
        backup schedule

SYNOPSIS
    gcloud alpha firestore backups schedules update
        --backup-schedule=BACKUP_SCHEDULE --database=DATABASE
        [--retention=RETENTION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud firestore backups delete` | `--backup=BACKUP` | REQUIRED FLAGS | The backup to operate on. |
| `gcloud firestore backups delete` | `--location=LOCATION` | REQUIRED FLAGS | The location to operate on. |
| `gcloud firestore backups describe` | `--backup=BACKUP` | REQUIRED FLAGS | The backup to operate on. |
| `gcloud firestore backups describe` | `--location=LOCATION` | REQUIRED FLAGS | The location to operate on. |
| `gcloud firestore backups list` | `--location=LOCATION` | FLAGS | The location to operate on. |
| `gcloud firestore backups list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud firestore backups list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud firestore backups list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud firestore backups list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud firestore backups list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud firestore backups schedules create` | `--database=DATABASE` | REQUIRED FLAGS | The database to operate on. |
| `gcloud firestore backups schedules create` | `--retention=RETENTION` | REQUIRED FLAGS | The rention of the backup. |
| `gcloud firestore backups schedules create` | `--recurrence=RECURRENCE` | REQUIRED FLAGS | The recurrence settings of a backup schedule. |
| `gcloud firestore backups schedules create` | `--day-of-week=DAY_OF_WEEK` | REQUIRED FLAGS | The day of week (UTC time zone) of when backups are created. |
| `gcloud firestore backups schedules delete` | `--backup-schedule=BACKUP_SCHEDULE` | REQUIRED FLAGS | The backup schedule to operate on. |
| `gcloud firestore backups schedules delete` | `--database=DATABASE` | REQUIRED FLAGS | The database to operate on. |
| `gcloud firestore backups schedules describe` | `--backup-schedule=BACKUP_SCHEDULE` | REQUIRED FLAGS | The backup schedule to operate on. |
| `gcloud firestore backups schedules describe` | `--database=DATABASE` | REQUIRED FLAGS | The database to operate on. |
| `gcloud firestore backups schedules list` | `--database=DATABASE` | REQUIRED FLAGS | The database to operate on. |
| `gcloud firestore backups schedules list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud firestore backups schedules list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud firestore backups schedules list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud firestore backups schedules list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud firestore backups schedules list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud firestore backups schedules update` | `--backup-schedule=BACKUP_SCHEDULE` | REQUIRED FLAGS | The backup schedule to operate on. |
| `gcloud firestore backups schedules update` | `--database=DATABASE` | REQUIRED FLAGS | The database to operate on. |
| `gcloud firestore backups schedules update` | `--retention=RETENTION` | OPTIONAL FLAGS | The rention of the backup. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Examples that omit the `--day-of-week` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--day-of-week=DAY_OF_WEEK`.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/firestore/backups (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
