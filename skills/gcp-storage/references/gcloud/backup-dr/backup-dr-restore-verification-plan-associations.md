---
source: https://docs.cloud.google.com/sdk/gcloud/reference/backup-dr/restore-verification-plan-associations
---

# gcloud backup-dr restore-verification-plan-associations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud backup-dr restore-verification-plan-associations create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder, also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud backup-dr restore-verification-plan-associations create - create a
        new restore verification plan association

SYNOPSIS
    gcloud backup-dr restore-verification-plan-associations create
        (RESTORE_VERIFICATION_PLAN_ASSOCIATION : --location=LOCATION
          --restore-verification-plan=RESTORE_VERIFICATION_PLAN)
        --resource-type=RESOURCE_TYPE --restore-template=RESTORE_TEMPLATE
        [--async] [--description=DESCRIPTION] [--labels=[KEY=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new restore verification plan association in the project.

EXAMPLES
    To create a new restore verification plan association sample-association
    under restore verification plan sample-plan in project PROJECT_ID and
    location us-central1 for resource type compute.googleapis.com/Instance with
    restore template
    projects/PROJECT_ID/locations/us-central1/restoreTemplates/sample-template,
    run:

        $ gcloud backup-dr restore-verification-plan-associations create \
            sample-association --restore-verification-plan=sample-plan \
            --project=PROJECT_ID --location=us-central1 \
            --resource-type=compute.googleapis.com/Instance \
            --restore-template=projects/PROJECT_ID/locations/us-central1/restoreTemplates/sample-template

POSITIONAL ARGUMENTS
     Restore Verification Plan Association resource - Name of the restore
     verification plan association to be created. Once created, this name can't
     be changed. The name must be unique for a restore verification plan. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument RESTORE_VERIFICATION_PLAN_ASSOCIATION on the
        command line with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       RESTORE_VERIFICATION_PLAN_ASSOCIATION
          ID of the Restore Verification Plan Association or fully qualified
          identifier for the Restore Verification Plan Association.

          To set the name attribute:
          + provide the argument RESTORE_VERIFICATION_PLAN_ASSOCIATION on the
            command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the Restore Verification Plan Association.

          To set the location attribute:
          + provide the argument RESTORE_VERIFICATION_PLAN_ASSOCIATION on the
            command line with a fully specified name;
          + provide the argument --location on the command line.

       --restore-verification-plan=RESTORE_VERIFICATION_PLAN
          The ID of the Restore Verification Plan.

          To set the restore-verification-plan attribute:
          + provide the argument RESTORE_VERIFICATION_PLAN_ASSOCIATION on the
            command line with a fully specified name;
          + provide the argument --restore-verification-plan on the command
            line.

REQUIRED FLAGS
     --resource-type=RESOURCE_TYPE
        Type of the Google Cloud resource to associate.

        For example:
        * compute.<UNIVERSE_DOMAIN>/Instance for Compute Engine instances.

     Restore Template resource - The Restore Template to associate with the
     workload. This represents a Cloud resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --restore-template on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument --restore-template on the command line with a
        fully specified name;
      * provide the argument --location on the command line.

     This must be specified.

       --restore-template=RESTORE_TEMPLATE
          ID of the Restore Template or fully qualified identifier for the
          Restore Template.

          To set the name attribute:
          + provide the argument --restore-template on the command line.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is True. Enabled by default, use --no-async to
        disable.

     --description=DESCRIPTION
        The description of the restore verification plan association.

     --labels=[KEY=VALUE,...]
        Optional resource labels to represent metadata provided by the user.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

BRIEF
    Creates a new restore verification plan association.

NOTES
    These variants are also available:

        $ gcloud alpha backup-dr restore-verification-plan-associations \
            create

        $ gcloud beta backup-dr restore-verification-plan-associations create
```

### gcloud backup-dr restore-verification-plan-associations delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud backup-dr restore-verification-plan-associations delete - delete the
        specified restore verification plan association

SYNOPSIS
    gcloud backup-dr restore-verification-plan-associations delete
        (RESTORE_VERIFICATION_PLAN_ASSOCIATION : --location=LOCATION
          --restore-verification-plan=RESTORE_VERIFICATION_PLAN) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete the specified restore verification plan association.

EXAMPLES
    To delete a restore verification plan association sample-association under
    restore verification plan sample-plan in project PROJECT_ID and
    location us-central1, run:

        $ gcloud backup-dr restore-verification-plan-associations delete \
            sample-association --restore-verification-plan=sample-plan \
            --project=PROJECT_ID --location=us-central1

POSITIONAL ARGUMENTS
     Restore Verification Plan Association resource - Name of the restore
     verification plan association to delete. The arguments in this group can
     be used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument restore_verification_plan_association on the
        command line with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       RESTORE_VERIFICATION_PLAN_ASSOCIATION
          ID of the Restore Verification Plan Association or fully qualified
          identifier for the Restore Verification Plan Association.

          To set the name attribute:
          + provide the argument restore_verification_plan_association on the
            command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the Restore Verification Plan Association.

          To set the location attribute:
          + provide the argument restore_verification_plan_association on the
            command line with a fully specified name;
          + provide the argument --location on the command line.

       --restore-verification-plan=RESTORE_VERIFICATION_PLAN
          The ID of the Restore Verification Plan.

          To set the restore-verification-plan attribute:
          + provide the argument restore_verification_plan_association on the
            command line with a fully specified name;
          + provide the argument --restore-verification-plan on the command
            line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is True. Enabled by default, use --no-async to
        disable.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

BRIEF
    Delete a specific restore verification plan association.

NOTES
    These variants are also available:

        $ gcloud alpha backup-dr restore-verification-plan-associations \
            delete

        $ gcloud beta backup-dr restore-verification-plan-associations delete
```

### gcloud backup-dr restore-verification-plan-associations describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`RESTORE_VERIFICATION_PLAN_ASSOCIATION_ID`, `RESTORE_VERIFICATION_PLAN_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud backup-dr restore-verification-plan-associations describe - show
        details of the restore verification plan association

SYNOPSIS
    gcloud backup-dr restore-verification-plan-associations describe
        (RESTORE_VERIFICATION_PLAN_ASSOCIATION : --location=LOCATION
          --restore-verification-plan=RESTORE_VERIFICATION_PLAN)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Show all configuration data associated with the specified restore
    verification plan association.

EXAMPLES
    To view details for restore verification plan association RESTORE_VERIFICATION_PLAN_ASSOCIATION_ID
    under restore verification plan RESTORE_VERIFICATION_PLAN_ID in location us-central1, run:

        $ gcloud backup-dr restore-verification-plan-associations describe \
            RESTORE_VERIFICATION_PLAN_ASSOCIATION_ID --restore-verification-plan=RESTORE_VERIFICATION_PLAN_ID \
            --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Restore verification plan association resource - Name of the restore
     verification plan association to describe. The arguments in this group can
     be used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument restore_verification_plan_association on the
        command line with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       RESTORE_VERIFICATION_PLAN_ASSOCIATION
          ID of the restore_verification_plan_association or fully qualified
          identifier for the restore_verification_plan_association.

          To set the restore_verification_plan_association attribute:
          + provide the argument restore_verification_plan_association on the
            command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location ID of the resource.

          To set the location attribute:
          + provide the argument restore_verification_plan_association on the
            command line with a fully specified name;
          + provide the argument --location on the command line.

       --restore-verification-plan=RESTORE_VERIFICATION_PLAN
          The ID of the Restore Verification Plan.

          To set the restore-verification-plan attribute:
          + provide the argument restore_verification_plan_association on the
            command line with a fully specified name;
          + provide the argument --restore-verification-plan on the command
            line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the backupdr/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/backup-disaster-recovery

NOTES
    These variants are also available:

        $ gcloud alpha backup-dr restore-verification-plan-associations \
            describe

        $ gcloud beta backup-dr restore-verification-plan-associations \
            describe
```

### gcloud backup-dr restore-verification-plan-associations list

```text
NAME
    gcloud backup-dr restore-verification-plan-associations list - list Backup
        and DR restore verification plan associations

SYNOPSIS
    gcloud backup-dr restore-verification-plan-associations list
        [--location=LOCATION
          --restore-verification-plan=RESTORE_VERIFICATION_PLAN]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List restore verification plan associations in the project for a specified
    restore verification plan.

EXAMPLES
    To list restore verification plan associations for restore verification
    plan my-plan in location us-central1, run:

        $ gcloud backup-dr restore-verification-plan-associations list \
            --restore-verification-plan=my-plan --location=us-central1

FLAGS
     Restore verification plan resource - Restore verification plan to list
     associations from. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --restore-verification-plan on the command line
        with a fully specified name;
      * default is all restore verification plans with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        Location ID of the resource.

        To set the location attribute:
        * provide the argument --restore-verification-plan on the command
          line with a fully specified name;
        * default is all restore verification plans with a fully specified
          name;
        * provide the argument --location on the command line;
        * default is all locations .

     --restore-verification-plan=RESTORE_VERIFICATION_PLAN
        ID of the restore_verification_plan or fully qualified identifier for
        the restore_verification_plan.

        To set the restore-verification-plan attribute:
        * provide the argument --restore-verification-plan on the command
          line;
        * default is all restore verification plans .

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
    This command uses the backupdr/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/backup-disaster-recovery

NOTES
    These variants are also available:

        $ gcloud alpha backup-dr restore-verification-plan-associations list

        $ gcloud beta backup-dr restore-verification-plan-associations list
```

### gcloud backup-dr restore-verification-plan-associations trigger-restore-verification

Adapted (not in the official docs): in this help text, the `trigger-restore-verification` example names the target project with the `PROJECT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud backup-dr restore-verification-plan-associations
        trigger-restore-verification - trigger a restore verification for an
        association

SYNOPSIS
    gcloud backup-dr restore-verification-plan-associations
        trigger-restore-verification
        (RESTORE_VERIFICATION_PLAN_ASSOCIATION : --location=LOCATION
          --restore-verification-plan=RESTORE_VERIFICATION_PLAN) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Trigger an on-demand restore verification for the specified restore
    verification plan association.

EXAMPLES
    To trigger a restore verification for association sample-association under
    restore verification plan sample-plan in project PROJECT_ID and
    location us-central1, run:

        $ gcloud backup-dr restore-verification-plan-associations \
            trigger-restore-verification sample-association \
            --restore-verification-plan=sample-plan \
            --project=PROJECT_ID --location=us-central1

POSITIONAL ARGUMENTS
     Restore Verification Plan Association resource - Name of the restore
     verification plan association to trigger. The arguments in this group can
     be used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument RESTORE_VERIFICATION_PLAN_ASSOCIATION on the
        command line with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       RESTORE_VERIFICATION_PLAN_ASSOCIATION
          ID of the Restore Verification Plan Association or fully qualified
          identifier for the Restore Verification Plan Association.

          To set the name attribute:
          + provide the argument RESTORE_VERIFICATION_PLAN_ASSOCIATION on the
            command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the Restore Verification Plan Association.

          To set the location attribute:
          + provide the argument RESTORE_VERIFICATION_PLAN_ASSOCIATION on the
            command line with a fully specified name;
          + provide the argument --location on the command line.

       --restore-verification-plan=RESTORE_VERIFICATION_PLAN
          The ID of the Restore Verification Plan.

          To set the restore-verification-plan attribute:
          + provide the argument RESTORE_VERIFICATION_PLAN_ASSOCIATION on the
            command line with a fully specified name;
          + provide the argument --restore-verification-plan on the command
            line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is True. Enabled by default, use --no-async to
        disable.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

BRIEF
    Trigger a restore verification for an association.

NOTES
    These variants are also available:

        $ gcloud alpha backup-dr restore-verification-plan-associations \
            trigger-restore-verification

        $ gcloud beta backup-dr restore-verification-plan-associations \
            trigger-restore-verification
```

### gcloud beta backup-dr restore-verification-plan-associations create

```text
NAME
    gcloud beta backup-dr restore-verification-plan-associations create -
        create a new restore verification plan association

SYNOPSIS
    gcloud beta backup-dr restore-verification-plan-associations create
        (RESTORE_VERIFICATION_PLAN_ASSOCIATION : --location=LOCATION
          --restore-verification-plan=RESTORE_VERIFICATION_PLAN)
        --resource-type=RESOURCE_TYPE --restore-template=RESTORE_TEMPLATE
        [--async] [--description=DESCRIPTION] [--labels=[KEY=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta backup-dr restore-verification-plan-associations delete

```text
NAME
    gcloud beta backup-dr restore-verification-plan-associations delete -
        delete the specified restore verification plan association

SYNOPSIS
    gcloud beta backup-dr restore-verification-plan-associations delete
        (RESTORE_VERIFICATION_PLAN_ASSOCIATION : --location=LOCATION
          --restore-verification-plan=RESTORE_VERIFICATION_PLAN) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta backup-dr restore-verification-plan-associations describe

```text
NAME
    gcloud beta backup-dr restore-verification-plan-associations describe -
        show details of the restore verification plan association

SYNOPSIS
    gcloud beta backup-dr restore-verification-plan-associations describe
        (RESTORE_VERIFICATION_PLAN_ASSOCIATION : --location=LOCATION
          --restore-verification-plan=RESTORE_VERIFICATION_PLAN)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta backup-dr restore-verification-plan-associations list

```text
NAME
    gcloud beta backup-dr restore-verification-plan-associations list - list
        Backup and DR restore verification plan associations

SYNOPSIS
    gcloud beta backup-dr restore-verification-plan-associations list
        [--location=LOCATION
          --restore-verification-plan=RESTORE_VERIFICATION_PLAN]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta backup-dr restore-verification-plan-associations trigger-restore-verification

```text
NAME
    gcloud beta backup-dr restore-verification-plan-associations
        trigger-restore-verification - trigger a restore verification for an
        association

SYNOPSIS
    gcloud beta backup-dr restore-verification-plan-associations
        trigger-restore-verification
        (RESTORE_VERIFICATION_PLAN_ASSOCIATION : --location=LOCATION
          --restore-verification-plan=RESTORE_VERIFICATION_PLAN) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha backup-dr restore-verification-plan-associations create

```text
NAME
    gcloud alpha backup-dr restore-verification-plan-associations create -
        create a new restore verification plan association

SYNOPSIS
    gcloud alpha backup-dr restore-verification-plan-associations create
        (RESTORE_VERIFICATION_PLAN_ASSOCIATION : --location=LOCATION
          --restore-verification-plan=RESTORE_VERIFICATION_PLAN)
        --resource-type=RESOURCE_TYPE --restore-template=RESTORE_TEMPLATE
        [--async] [--description=DESCRIPTION] [--labels=[KEY=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha backup-dr restore-verification-plan-associations delete

```text
NAME
    gcloud alpha backup-dr restore-verification-plan-associations delete -
        delete the specified restore verification plan association

SYNOPSIS
    gcloud alpha backup-dr restore-verification-plan-associations delete
        (RESTORE_VERIFICATION_PLAN_ASSOCIATION : --location=LOCATION
          --restore-verification-plan=RESTORE_VERIFICATION_PLAN) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha backup-dr restore-verification-plan-associations describe

```text
NAME
    gcloud alpha backup-dr restore-verification-plan-associations describe -
        show details of the restore verification plan association

SYNOPSIS
    gcloud alpha backup-dr restore-verification-plan-associations describe
        (RESTORE_VERIFICATION_PLAN_ASSOCIATION : --location=LOCATION
          --restore-verification-plan=RESTORE_VERIFICATION_PLAN)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha backup-dr restore-verification-plan-associations list

```text
NAME
    gcloud alpha backup-dr restore-verification-plan-associations list - list
        Backup and DR restore verification plan associations

SYNOPSIS
    gcloud alpha backup-dr restore-verification-plan-associations list
        [--location=LOCATION
          --restore-verification-plan=RESTORE_VERIFICATION_PLAN]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha backup-dr restore-verification-plan-associations trigger-restore-verification

```text
NAME
    gcloud alpha backup-dr restore-verification-plan-associations
        trigger-restore-verification - trigger a restore verification for an
        association

SYNOPSIS
    gcloud alpha backup-dr restore-verification-plan-associations
        trigger-restore-verification
        (RESTORE_VERIFICATION_PLAN_ASSOCIATION : --location=LOCATION
          --restore-verification-plan=RESTORE_VERIFICATION_PLAN) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud backup-dr restore-verification-plan-associations create` | `RESTORE_VERIFICATION_PLAN_ASSOCIATION` | POSITIONAL ARGUMENTS | ID of the Restore Verification Plan Association or fully qualified identifier for the Restore Verification Plan Association. |
| `gcloud backup-dr restore-verification-plan-associations create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Restore Verification Plan Association. |
| `gcloud backup-dr restore-verification-plan-associations create` | `--restore-verification-plan=RESTORE_VERIFICATION_PLAN` | POSITIONAL ARGUMENTS | The ID of the Restore Verification Plan. |
| `gcloud backup-dr restore-verification-plan-associations create` | `--resource-type=RESOURCE_TYPE` | REQUIRED FLAGS | Type of the Google Cloud resource to associate. |
| `gcloud backup-dr restore-verification-plan-associations create` | `--restore-template=RESTORE_TEMPLATE` | REQUIRED FLAGS | ID of the Restore Template or fully qualified identifier for the Restore Template. |
| `gcloud backup-dr restore-verification-plan-associations create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud backup-dr restore-verification-plan-associations create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | The description of the restore verification plan association. |
| `gcloud backup-dr restore-verification-plan-associations create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | Optional resource labels to represent metadata provided by the user. |
| `gcloud backup-dr restore-verification-plan-associations delete` | `RESTORE_VERIFICATION_PLAN_ASSOCIATION` | POSITIONAL ARGUMENTS | ID of the Restore Verification Plan Association or fully qualified identifier for the Restore Verification Plan Association. |
| `gcloud backup-dr restore-verification-plan-associations delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Restore Verification Plan Association. |
| `gcloud backup-dr restore-verification-plan-associations delete` | `--restore-verification-plan=RESTORE_VERIFICATION_PLAN` | POSITIONAL ARGUMENTS | The ID of the Restore Verification Plan. |
| `gcloud backup-dr restore-verification-plan-associations delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud backup-dr restore-verification-plan-associations describe` | `RESTORE_VERIFICATION_PLAN_ASSOCIATION` | POSITIONAL ARGUMENTS | ID of the restore\_verification\_plan\_association or fully qualified identifier for the restore\_verification\_plan\_association. |
| `gcloud backup-dr restore-verification-plan-associations describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location ID of the resource. |
| `gcloud backup-dr restore-verification-plan-associations describe` | `--restore-verification-plan=RESTORE_VERIFICATION_PLAN` | POSITIONAL ARGUMENTS | The ID of the Restore Verification Plan. |
| `gcloud backup-dr restore-verification-plan-associations list` | `--location=LOCATION` | FLAGS | Location ID of the resource. |
| `gcloud backup-dr restore-verification-plan-associations list` | `--restore-verification-plan=RESTORE_VERIFICATION_PLAN` | FLAGS | ID of the restore\_verification\_plan or fully qualified identifier for the restore\_verification\_plan. |
| `gcloud backup-dr restore-verification-plan-associations list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud backup-dr restore-verification-plan-associations list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud backup-dr restore-verification-plan-associations list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud backup-dr restore-verification-plan-associations list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud backup-dr restore-verification-plan-associations list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud backup-dr restore-verification-plan-associations trigger-restore-verification` | `RESTORE_VERIFICATION_PLAN_ASSOCIATION` | POSITIONAL ARGUMENTS | ID of the Restore Verification Plan Association or fully qualified identifier for the Restore Verification Plan Association. |
| `gcloud backup-dr restore-verification-plan-associations trigger-restore-verification` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Restore Verification Plan Association. |
| `gcloud backup-dr restore-verification-plan-associations trigger-restore-verification` | `--restore-verification-plan=RESTORE_VERIFICATION_PLAN` | POSITIONAL ARGUMENTS | The ID of the Restore Verification Plan. |
| `gcloud backup-dr restore-verification-plan-associations trigger-restore-verification` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `trigger-restore-verification` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/backup-dr/restore-verification-plan-associations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
