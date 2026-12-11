---
source: https://docs.cloud.google.com/sdk/gcloud/reference/netapp/backup-policies
---

# gcloud netapp backup-policies

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud netapp backup-policies create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud netapp backup-policies create - create a Cloud NetApp Backup Policy

SYNOPSIS
    gcloud netapp backup-policies create (BACKUP_POLICY : --location=LOCATION)
        [--async] [--description=DESCRIPTION] [--enabled=ENABLED]
        [--labels=[KEY=VALUE,...]]
        [--daily-backup-limit=DAILY_BACKUP_LIMIT
          --monthly-backup-limit=MONTHLY_BACKUP_LIMIT
          --weekly-backup-limit=WEEKLY_BACKUP_LIMIT] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Creates a Backup Policy for Cloud NetApp Volumes.

EXAMPLES
    The following command creates a Backup Policy named BACKUP_POLICY with all
    possible arguments:

        $ gcloud netapp backup-policies create BACKUP_POLICY \
          --location=us-central1 --enabled=true --daily-backup-limit=3 \
          --weekly-backup-limit=5 --monthly-backup-limit=2 \
          --description="first backup policy" --labels=key1=val1 \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Backup policy resource - The Backup Policy to create The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument backup_policy on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       BACKUP_POLICY
          ID of the backup_policy or fully qualified identifier for the
          backup_policy.

          To set the backup_policy attribute:
          + provide the argument backup_policy on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the backup_policy.

          To set the location attribute:
          + provide the argument backup_policy on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + set the property netapp/location.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        A description of the Cloud NetApp Backup Policy

     --enabled=ENABLED
        The Boolean value indiciating whether backups are made automatically
        according to the schedules. If enabled, this will be applied to all
        volumes that have this backup policy attached and enforced on the
        volume level. If not specified, the default is true.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     Add backup limit arguments.

     --daily-backup-limit=DAILY_BACKUP_LIMIT
        Maximum number of daily backups to keep. Note that the minimum daily
        backup limit is 2.

     --monthly-backup-limit=MONTHLY_BACKUP_LIMIT
        Number of monthly backups to keep. Note that the sum of daily, weekly
        and monthly backups should be greater than 1

     --weekly-backup-limit=WEEKLY_BACKUP_LIMIT
        Number of weekly backups to keep. Note that the sum of daily, weekly
        and monthly backups should be greater than 1

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta netapp backup-policies create
```

### gcloud netapp backup-policies delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder, and adds `--location=LOCATION`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud netapp backup-policies delete - delete a Cloud NetApp Volumes Backup
        Policy

SYNOPSIS
    gcloud netapp backup-policies delete (BACKUP_POLICY : --location=LOCATION)
        [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Backup Policy

EXAMPLES
    The following command deletes a Backup Policy instance named BACKUP_POLICY
    in the default netapp/location

        $ gcloud netapp backup-policies delete BACKUP_POLICY \
            --project=PROJECT_ID \
            --location=LOCATION

    To delete a Backup Policy named BACKUP_POLICY asynchronously, run the
    following command:

        $ gcloud netapp backup-policies delete BACKUP_POLICY --async \
            --project=PROJECT_ID \
            --location=LOCATION

POSITIONAL ARGUMENTS
     Backup policy resource - The Backup Policy to delete The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument backup_policy on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       BACKUP_POLICY
          ID of the backup_policy or fully qualified identifier for the
          backup_policy.

          To set the backup_policy attribute:
          + provide the argument backup_policy on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the backup_policy.

          To set the location attribute:
          + provide the argument backup_policy on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + set the property netapp/location.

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

NOTES
    This variant is also available:

        $ gcloud beta netapp backup-policies delete
```

### gcloud netapp backup-policies describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, and adds `--location=LOCATION`, which the SYNOPSIS requires with the short ID, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud netapp backup-policies describe - show metadata for a Cloud NetApp
        Volumes Backup Policy

SYNOPSIS
    gcloud netapp backup-policies describe
        (BACKUP_POLICY : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a Backup Policy

EXAMPLES
    The following command gets metadata using describe for a Backup Policy
    named BACKUP_POLICY in the default netapp/location:

        $ gcloud netapp backup-policies describe BACKUP_POLICY \
            --project=PROJECT_ID \
            --location=LOCATION

    To get metadata on a Backup Policy named BACKUP_POLICY in a specified
    location, run:

        $ gcloud netapp backup-policies describe BACKUP_POLICY \
          --location=us-central1 \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Backup policy resource - The Backup Policy to describe. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument backup_policy on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       BACKUP_POLICY
          ID of the backup_policy or fully qualified identifier for the
          backup_policy.

          To set the backup_policy attribute:
          + provide the argument backup_policy on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the backup_policy.

          To set the location attribute:
          + provide the argument backup_policy on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + set the property netapp/location.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta netapp backup-policies describe
```

### gcloud netapp backup-policies list

```text
NAME
    gcloud netapp backup-policies list - list Cloud NetApp Volumes Backup
        Policies

SYNOPSIS
    gcloud netapp backup-policies list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Lists Backup Policies for Cloud NetApp Volumes

EXAMPLES
    The following command lists all Backup Policies in the default
    netapp/location

        $ gcloud netapp backup-policies list

    To list all Backup Policies in a specified location, run:

        $ gcloud netapp backup-policies list --location=us-central1

FLAGS
     Location resource - The location in which to list Backup Policies. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * uses all locations by default. with a fully specified name;
      * set the property netapp/location with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line;
        * uses all locations by default.;
        * set the property netapp/location.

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
    This variant is also available:

        $ gcloud beta netapp backup-policies list
```

### gcloud netapp backup-policies update

Adapted (not in the official docs): in this help text, the `--clear-labels` examples in the flag descriptions add the arguments that the SYNOPSIS requires and the target project (`BACKUP_POLICY_ID --location=LOCATION --project=PROJECT_ID`); the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud netapp backup-policies update - update a Cloud NetApp Volumes Backup
        Policies

SYNOPSIS
    gcloud netapp backup-policies update (BACKUP_POLICY : --location=LOCATION)
        [--async] [--description=DESCRIPTION] [--enabled=ENABLED]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--daily-backup-limit=DAILY_BACKUP_LIMIT
          --monthly-backup-limit=MONTHLY_BACKUP_LIMIT
          --weekly-backup-limit=WEEKLY_BACKUP_LIMIT] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Updates a Backup Policy

EXAMPLES
    The following command updates a Backup Policy named BACKUP_POLICY with all
    possible arguments

        $ gcloud netapp backup-policies update BACKUP_POLICY \
          --location=us-central1 --enabled=True --daily-backup-limit=5 \
          --weekly-backup-limit=3 --monthly-backup-limit=2 \
          --project=PROJECT_ID

    To update a Backup Policy named BACKUP_POLICY asynchronously, run the
    following command:

        $ gcloud netapp backup-policies update BACKUP_POLICY --async \
          --location=us-central1 --enabled=True --daily-backup-limit=5 \
          --weekly-backup-limit=3 --monthly-backup-limit=2 \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Backup policy resource - The Backup Policy to update The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument backup_policy on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       BACKUP_POLICY
          ID of the backup_policy or fully qualified identifier for the
          backup_policy.

          To set the backup_policy attribute:
          + provide the argument backup_policy on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the backup_policy.

          To set the location attribute:
          + provide the argument backup_policy on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + set the property netapp/location.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        A description of the Cloud NetApp Backup Policy

     --enabled=ENABLED
        The Boolean value indiciating whether backups are made automatically
        according to the schedules. If enabled, this will be applied to all
        volumes that have this backup policy attached and enforced on the
        volume level. If not specified, the default is true.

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

              $ gcloud netapp backup-policies update BACKUP_POLICY_ID --location=LOCATION --project=PROJECT_ID --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud netapp backup-policies update BACKUP_POLICY_ID --location=LOCATION --project=PROJECT_ID --clear-labels \
                --update-labels foo=bar,baz=qux

       --remove-labels=[KEY,...]
          List of label keys to remove. If a label does not exist it is
          silently ignored. If --update-labels is also specified then
          --update-labels is applied first.

     Add backup limit arguments.

     --daily-backup-limit=DAILY_BACKUP_LIMIT
        Maximum number of daily backups to keep. Note that the minimum daily
        backup limit is 2.

     --monthly-backup-limit=MONTHLY_BACKUP_LIMIT
        Number of monthly backups to keep. Note that the sum of daily, weekly
        and monthly backups should be greater than 1

     --weekly-backup-limit=WEEKLY_BACKUP_LIMIT
        Number of weekly backups to keep. Note that the sum of daily, weekly
        and monthly backups should be greater than 1

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta netapp backup-policies update
```

### gcloud beta netapp backup-policies create

```text
NAME
    gcloud beta netapp backup-policies create - create a Cloud NetApp Backup
        Policy

SYNOPSIS
    gcloud beta netapp backup-policies create
        (BACKUP_POLICY : --location=LOCATION) [--async]
        [--description=DESCRIPTION] [--enabled=ENABLED]
        [--labels=[KEY=VALUE,...]]
        [--daily-backup-limit=DAILY_BACKUP_LIMIT
          --monthly-backup-limit=MONTHLY_BACKUP_LIMIT
          --weekly-backup-limit=WEEKLY_BACKUP_LIMIT] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta netapp backup-policies delete

```text
NAME
    gcloud beta netapp backup-policies delete - delete a Cloud NetApp Volumes
        Backup Policy

SYNOPSIS
    gcloud beta netapp backup-policies delete
        (BACKUP_POLICY : --location=LOCATION) [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta netapp backup-policies describe

```text
NAME
    gcloud beta netapp backup-policies describe - show metadata for a Cloud
        NetApp Volumes Backup Policy

SYNOPSIS
    gcloud beta netapp backup-policies describe
        (BACKUP_POLICY : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta netapp backup-policies list

```text
NAME
    gcloud beta netapp backup-policies list - list Cloud NetApp Volumes Backup
        Policies

SYNOPSIS
    gcloud beta netapp backup-policies list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta netapp backup-policies update

```text
NAME
    gcloud beta netapp backup-policies update - update a Cloud NetApp Volumes
        Backup Policies

SYNOPSIS
    gcloud beta netapp backup-policies update
        (BACKUP_POLICY : --location=LOCATION) [--async]
        [--description=DESCRIPTION] [--enabled=ENABLED]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--daily-backup-limit=DAILY_BACKUP_LIMIT
          --monthly-backup-limit=MONTHLY_BACKUP_LIMIT
          --weekly-backup-limit=WEEKLY_BACKUP_LIMIT] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud netapp backup-policies create` | `BACKUP_POLICY` | POSITIONAL ARGUMENTS | ID of the backup\_policy or fully qualified identifier for the backup\_policy. |
| `gcloud netapp backup-policies create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the backup\_policy. |
| `gcloud netapp backup-policies create` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud netapp backup-policies create` | `--description=DESCRIPTION` | FLAGS | A description of the Cloud NetApp Backup Policy |
| `gcloud netapp backup-policies create` | `--enabled=ENABLED` | FLAGS | The Boolean value indiciating whether backups are made automatically according to the schedules. |
| `gcloud netapp backup-policies create` | `--labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud netapp backup-policies create` | `--daily-backup-limit=DAILY_BACKUP_LIMIT` | FLAGS | Maximum number of daily backups to keep. |
| `gcloud netapp backup-policies create` | `--monthly-backup-limit=MONTHLY_BACKUP_LIMIT` | FLAGS | Number of monthly backups to keep. |
| `gcloud netapp backup-policies create` | `--weekly-backup-limit=WEEKLY_BACKUP_LIMIT` | FLAGS | Number of weekly backups to keep. |
| `gcloud netapp backup-policies delete` | `BACKUP_POLICY` | POSITIONAL ARGUMENTS | ID of the backup\_policy or fully qualified identifier for the backup\_policy. |
| `gcloud netapp backup-policies delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the backup\_policy. |
| `gcloud netapp backup-policies delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud netapp backup-policies describe` | `BACKUP_POLICY` | POSITIONAL ARGUMENTS | ID of the backup\_policy or fully qualified identifier for the backup\_policy. |
| `gcloud netapp backup-policies describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the backup\_policy. |
| `gcloud netapp backup-policies list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud netapp backup-policies list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud netapp backup-policies list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud netapp backup-policies list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud netapp backup-policies list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud netapp backup-policies list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud netapp backup-policies update` | `BACKUP_POLICY` | POSITIONAL ARGUMENTS | ID of the backup\_policy or fully qualified identifier for the backup\_policy. |
| `gcloud netapp backup-policies update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the backup\_policy. |
| `gcloud netapp backup-policies update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud netapp backup-policies update` | `--description=DESCRIPTION` | FLAGS | A description of the Cloud NetApp Backup Policy |
| `gcloud netapp backup-policies update` | `--enabled=ENABLED` | FLAGS | The Boolean value indiciating whether backups are made automatically according to the schedules. |
| `gcloud netapp backup-policies update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud netapp backup-policies update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud netapp backup-policies update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |
| `gcloud netapp backup-policies update` | `--daily-backup-limit=DAILY_BACKUP_LIMIT` | FLAGS | Maximum number of daily backups to keep. |
| `gcloud netapp backup-policies update` | `--monthly-backup-limit=MONTHLY_BACKUP_LIMIT` | FLAGS | Number of monthly backups to keep. |
| `gcloud netapp backup-policies update` | `--weekly-backup-limit=WEEKLY_BACKUP_LIMIT` | FLAGS | Number of weekly backups to keep. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Examples that omit the `--location` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud netapp backup-policies update` (added: `BACKUP_POLICY_ID --location=LOCATION --project=PROJECT_ID`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it. Those that omit the `--location` that the SYNOPSIS requires with the short ID (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/netapp/backup-policies (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
