---
source: https://docs.cloud.google.com/sdk/gcloud/reference/filestore/backups
---

# gcloud filestore backups

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud filestore backups create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud filestore backups create - create a Filestore backup

SYNOPSIS
    gcloud filestore backups create BACKUP --file-share=FILE_SHARE
        --instance=INSTANCE --region=REGION
        (--instance-location=INSTANCE_LOCATION | --instance-zone=INSTANCE_ZONE)
        [--async] [--description=DESCRIPTION] [--kms-key=KMS_KEY]
        [--labels=[KEY=VALUE,...]] [--tags=[KEY=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a Filestore backup of an instance file share.

    This command can fail for the following reasons:
      o A backup with the same name already exists.
      o The active account does not have permission to create backups.

EXAMPLES
    To create a backup with the name 'my-backup' and description 'My backup
    description' in a particular region like 'us-central1' from an instance
    called 'my-instance' in 'us-central1-c' and the source file share called
    'my-fs', run:

        $ gcloud filestore backups create my-backup --instance=my-instance \
            --file-share=my-fs --instance-zone=us-central1-c \
            --region=us-central1 --description="My backup description" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     BACKUP
        Arguments and flags that specify the Filestore backup you want to
        create.

REQUIRED FLAGS
     --file-share=FILE_SHARE
        File share name on the Filestore instance to backup.

     --instance=INSTANCE
        Share name of the Filestore instance you want to backup.

     --region=REGION
        Region (e.g. us-central1) for the backup.

     Exactly one of these must be specified:

       --instance-location=INSTANCE_LOCATION
          Region of the Filestore instance.

       --instance-zone=INSTANCE_ZONE
          Zone of the Filestore instance.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        Description for the backup. Limit: 2048 characters.

     --kms-key=KMS_KEY
        CMEK for backup in the form of
        projects/{project}/locations/{location}/keyRings/{key-ring}/cryptoKeys/{crypto-key}

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

     --tags=[KEY=VALUE,...]
        List of tag KEY=VALUE pairs to add.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the file/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/filestore/

NOTES
    These variants are also available:

        $ gcloud alpha filestore backups create

        $ gcloud beta filestore backups create
```

### gcloud filestore backups delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`BACKUP_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud filestore backups delete - delete a Filestore backup

SYNOPSIS
    gcloud filestore backups delete BACKUP --region=REGION [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Filestore backup.

    This command can fail for the following reasons:
      o The backup specified does not exist.
      o The active account does not have permission to delete the given
        backup.

EXAMPLES
    The following command deletes a backup with the name 'BACKUP_ID' in the
    region us-central1:

        $ gcloud filestore backups delete BACKUP_ID --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     BACKUP
        Arguments and flags that specify the Filestore backup you want to
        delete.

REQUIRED FLAGS
     --region=REGION
        Compute region (e.g. us-central1) for the backup.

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
    This command uses the file/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/filestore/

NOTES
    These variants are also available:

        $ gcloud alpha filestore backups delete

        $ gcloud beta filestore backups delete
```

### gcloud filestore backups describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`BACKUP_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud filestore backups describe - describe a Filestore backup

SYNOPSIS
    gcloud filestore backups describe BACKUP --region=REGION
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Displays all data associated with a Filestore backup given a valid backup
    name.

    This command can fail for the following reasons:
      o The backup specified does not exist.
      o The active account does not have permission to access the given
        backup.

EXAMPLES
    To display all data associated with a backup of the name 'BACKUP_ID' in the
    region us-central1:

        $ gcloud filestore backups describe BACKUP_ID --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     BACKUP
        Arguments and flags that specify the Filestore backup you want to
        create.

REQUIRED FLAGS
     --region=REGION
        Region (e.g. us-central1) for the backup.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the file/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/filestore/

NOTES
    These variants are also available:

        $ gcloud alpha filestore backups describe

        $ gcloud beta filestore backups describe
```

### gcloud filestore backups list

```text
NAME
    gcloud filestore backups list - list Filestore backups

SYNOPSIS
    gcloud filestore backups list [--region=REGION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all Filestore backups in a project for either a specified region or
    for all region.

    To specify the maximum number of backups to list, use the --limit flag.

EXAMPLES
    To list up to five backups, run:

        $ gcloud filestore backups list --limit=5

FLAGS
     --region=REGION
        The region of the Backups to display. If unspecified, all backups will
        be listed.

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
    This command uses the file/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/filestore/

NOTES
    These variants are also available:

        $ gcloud alpha filestore backups list

        $ gcloud beta filestore backups list
```

### gcloud filestore backups update

Adapted (not in the official docs): in this help text, the `--clear-labels` examples in the flag descriptions add the arguments that the SYNOPSIS requires and the target project (`BACKUP --region=REGION --project=PROJECT_ID`); the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`BACKUP_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud filestore backups update - update a Filestore backup

SYNOPSIS
    gcloud filestore backups update BACKUP --region=REGION [--async]
        [--description=DESCRIPTION] [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update the metadata of a Filestore backup.

    This command can fail for the following reasons:
      o The backup specified does not exist.
      o The active account does not have permission to update the given
        backup.

EXAMPLES
    The following command updates the Filestore Backup named 'BACKUP_ID' in
    region us-central1 to change the description to 'A new description.'

        $ gcloud filestore backups update BACKUP_ID --region=us-central1 \
            --description="A new description." \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     BACKUP
        Arguments and flags that specify the Filestore backup you want to
        update.

REQUIRED FLAGS
     --region=REGION
        Compute region (e.g. us-central1) for the backup.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        Description of the backup.

     --update-labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to update. If a label exists, its value
        is modified. Otherwise, a new label is created.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     At most one of these can be specified:

       --clear-labels
          Remove all labels. If --update-labels is also specified then
          --clear-labels is applied first.

          For example, to remove all labels:

              $ gcloud filestore backups update BACKUP --region=REGION --project=PROJECT_ID --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud filestore backups update BACKUP --region=REGION --project=PROJECT_ID --clear-labels \
                --update-labels foo=bar,baz=qux

       --remove-labels=[KEY,...]
          List of label keys to remove. If a label does not exist it is
          silently ignored. If --update-labels is also specified then
          --update-labels is applied first.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the file/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/filestore/

NOTES
    These variants are also available:

        $ gcloud alpha filestore backups update

        $ gcloud beta filestore backups update
```

### gcloud beta filestore backups create

```text
NAME
    gcloud beta filestore backups create - create a Filestore backup

SYNOPSIS
    gcloud beta filestore backups create BACKUP --file-share=FILE_SHARE
        --instance=INSTANCE --region=REGION
        (--instance-location=INSTANCE_LOCATION | --instance-zone=INSTANCE_ZONE)
        [--async] [--description=DESCRIPTION] [--kms-key=KMS_KEY]
        [--labels=[KEY=VALUE,...]] [--tags=[KEY=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta filestore backups delete

```text
NAME
    gcloud beta filestore backups delete - delete a Filestore backup

SYNOPSIS
    gcloud beta filestore backups delete BACKUP --region=REGION [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta filestore backups describe

```text
NAME
    gcloud beta filestore backups describe - describe a Filestore backup

SYNOPSIS
    gcloud beta filestore backups describe BACKUP --region=REGION
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta filestore backups list

```text
NAME
    gcloud beta filestore backups list - list Filestore backups

SYNOPSIS
    gcloud beta filestore backups list [--region=REGION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta filestore backups update

```text
NAME
    gcloud beta filestore backups update - update a Filestore backup

SYNOPSIS
    gcloud beta filestore backups update BACKUP --region=REGION [--async]
        [--description=DESCRIPTION] [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha filestore backups create

```text
NAME
    gcloud alpha filestore backups create - create a Filestore backup

SYNOPSIS
    gcloud alpha filestore backups create BACKUP --file-share=FILE_SHARE
        --instance=INSTANCE --instance-zone=INSTANCE_ZONE --region=REGION
        [--async] [--description=DESCRIPTION] [--labels=[KEY=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha filestore backups delete

```text
NAME
    gcloud alpha filestore backups delete - delete a Filestore backup

SYNOPSIS
    gcloud alpha filestore backups delete BACKUP --region=REGION [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha filestore backups describe

```text
NAME
    gcloud alpha filestore backups describe - describe a Filestore backup

SYNOPSIS
    gcloud alpha filestore backups describe BACKUP --region=REGION
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha filestore backups list

```text
NAME
    gcloud alpha filestore backups list - list Filestore backups

SYNOPSIS
    gcloud alpha filestore backups list [--region=REGION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha filestore backups update

```text
NAME
    gcloud alpha filestore backups update - update a Filestore backup

SYNOPSIS
    gcloud alpha filestore backups update BACKUP --region=REGION [--async]
        [--description=DESCRIPTION] [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud filestore backups create` | `BACKUP` | POSITIONAL ARGUMENTS | Arguments and flags that specify the Filestore backup you want to create. |
| `gcloud filestore backups create` | `--file-share=FILE_SHARE` | REQUIRED FLAGS | File share name on the Filestore instance to backup. |
| `gcloud filestore backups create` | `--instance=INSTANCE` | REQUIRED FLAGS | Share name of the Filestore instance you want to backup. |
| `gcloud filestore backups create` | `--region=REGION` | REQUIRED FLAGS | Region (e.g. us-central1) for the backup. |
| `gcloud filestore backups create` | `--instance-location=INSTANCE_LOCATION` | REQUIRED FLAGS | Region of the Filestore instance. |
| `gcloud filestore backups create` | `--instance-zone=INSTANCE_ZONE` | REQUIRED FLAGS | Zone of the Filestore instance. |
| `gcloud filestore backups create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud filestore backups create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Description for the backup. |
| `gcloud filestore backups create` | `--kms-key=KMS_KEY` | OPTIONAL FLAGS | CMEK for backup in the form of projects/{project}/locations/{location}/keyRings/{key-ring}/cryptoKeys/{crypto-key} |
| `gcloud filestore backups create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud filestore backups create` | `--tags=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of tag KEY=VALUE pairs to add. |
| `gcloud filestore backups delete` | `BACKUP` | POSITIONAL ARGUMENTS | Arguments and flags that specify the Filestore backup you want to delete. |
| `gcloud filestore backups delete` | `--region=REGION` | REQUIRED FLAGS | Compute region (e.g. us-central1) for the backup. |
| `gcloud filestore backups delete` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud filestore backups describe` | `BACKUP` | POSITIONAL ARGUMENTS | Arguments and flags that specify the Filestore backup you want to create. |
| `gcloud filestore backups describe` | `--region=REGION` | REQUIRED FLAGS | Region (e.g. us-central1) for the backup. |
| `gcloud filestore backups list` | `--region=REGION` | FLAGS | The region of the Backups to display. |
| `gcloud filestore backups list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud filestore backups list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud filestore backups list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud filestore backups list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud filestore backups list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud filestore backups update` | `BACKUP` | POSITIONAL ARGUMENTS | Arguments and flags that specify the Filestore backup you want to update. |
| `gcloud filestore backups update` | `--region=REGION` | REQUIRED FLAGS | Compute region (e.g. us-central1) for the backup. |
| `gcloud filestore backups update` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud filestore backups update` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Description of the backup. |
| `gcloud filestore backups update` | `--update-labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud filestore backups update` | `--clear-labels` | OPTIONAL FLAGS | Remove all labels. |
| `gcloud filestore backups update` | `--remove-labels=[KEY,...]` | OPTIONAL FLAGS | List of label keys to remove. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`BACKUP_ID`), also in their descriptions.
- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud filestore backups update` (added: `BACKUP --region=REGION --project=PROJECT_ID`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/filestore/backups (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
