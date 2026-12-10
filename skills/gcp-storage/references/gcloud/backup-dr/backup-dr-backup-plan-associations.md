---
source: https://docs.cloud.google.com/sdk/gcloud/reference/backup-dr/backup-plan-associations
---

# gcloud backup-dr backup-plan-associations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud backup-dr backup-plan-associations create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder, and adds `--workload-project=WORKLOAD_PROJECT`, which names the project of the association explicitly (optional: it defaults to `--project`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud backup-dr backup-plan-associations create - create a new backup plan
        association

SYNOPSIS
    gcloud backup-dr backup-plan-associations create
        (BACKUP_PLAN_ASSOCIATION
          : --location=LOCATION --workload-project=WORKLOAD_PROJECT)
        --backup-plan=BACKUP_PLAN --resource=RESOURCE
        --resource-type=RESOURCE_TYPE [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new backup plan association in the project. It can only be created
    in locations where Backup and DR is available.

EXAMPLES
    To create a new backup plan association sample-bpa in project
    PROJECT_ID and location us-central1 for resource sample-resource-uri
    with backup plan sample-backup-plan, run:

        $ gcloud backup-dr backup-plan-associations create sample-bpa \
            --project=PROJECT_ID --location=us-central1 \
            --backup-plan=sample-backup-plan --resource=sample-resource-uri \
            --workload-project=WORKLOAD_PROJECT

POSITIONAL ARGUMENTS
     Backup Plan Association resource - Name of the backup plan association to
     be created. Once the backup plan association is created, this name can't
     be changed. The name must be unique for a project and location. To create
     backup plan associations in a project that's different from the backup
     plan, use the --workload-project flag. The arguments in this group can be
     used to specify the attributes of this resource.

     This must be specified.

       BACKUP_PLAN_ASSOCIATION
          ID of the Backup Plan Association or fully qualified identifier for
          the Backup Plan Association.

          To set the name attribute:
          + provide the argument BACKUP_PLAN_ASSOCIATION on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the Backup Plan Association.

          To set the location attribute:
          + provide the argument BACKUP_PLAN_ASSOCIATION on the command line
            with a fully specified name;
          + provide the argument --location on the command line.

       --workload-project=WORKLOAD_PROJECT
          Cloud project id for the Backup Plan Association.

          To set the workload-project attribute:
          + provide the argument BACKUP_PLAN_ASSOCIATION on the command line
            with a fully specified name;
          + provide the argument --workload-project on the command line;
          + provide the argument --project on the command line;
          + set the property core/project.

REQUIRED FLAGS
     Backup Plan resource - The backup plan to be applied to the resource.
     E.g.,
     projects/sample-project/locations/us-central1/backupPlans/sample-backup-plan
     This represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --backup-plan on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument --backup-plan on the command line with a fully
        specified name;
      * provide the argument --location on the command line.

     This must be specified.

       --backup-plan=BACKUP_PLAN
          ID of the Backup Plan or fully qualified identifier for the Backup
          Plan.

          To set the name attribute:
          + provide the argument --backup-plan on the command line.

     --resource=RESOURCE
        The resource to which the backup plan is to be applied. E.g.,
        projects/sample-project/zones/us-central1-a/instances/sample-instance

     --resource-type=RESOURCE_TYPE
        Type of resource to which the backup plan should be applied.

        For example:
        * compute.<UNIVERSE_DOMAIN>/Instance for Compute Engine instances.
        * file.<UNIVERSE_DOMAIN>/Instance for Filestore instances.

OPTIONAL FLAGS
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
    Creates a new backup plan association

NOTES
    These variants are also available:

        $ gcloud alpha backup-dr backup-plan-associations create

        $ gcloud beta backup-dr backup-plan-associations create
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud backup-dr backup-plan-associations create sample-bpa \
    --project=PROJECT_ID \
    --location=us-central1 \
    --backup-plan=sample-backup-plan \
    --resource=sample-resource-uri \
    --resource-type=compute.googleapis.com/Instance \
    --workload-project=WORKLOAD_PROJECT
```

### gcloud backup-dr backup-plan-associations delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder, and adds `--workload-project=WORKLOAD_PROJECT`, which names the project of the association explicitly (optional: it defaults to `--project`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud backup-dr backup-plan-associations delete - delete the specified
        backup plan association

SYNOPSIS
    gcloud backup-dr backup-plan-associations delete
        (BACKUP_PLAN_ASSOCIATION
          : --location=LOCATION --workload-project=WORKLOAD_PROJECT) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete the specified backup plan association.

EXAMPLES
    To delete a backup plan association sample-bpa in project PROJECT_ID
    and location us-central1 , run:

        $ gcloud backup-dr backup-plan-associations delete sample-bpa \
            --project=PROJECT_ID --location=us-central1 \
            --workload-project=WORKLOAD_PROJECT

POSITIONAL ARGUMENTS
     Backup Plan Association resource - Name of the backup plan association to
     delete. The arguments in this group can be used to specify the attributes
     of this resource.

     This must be specified.

       BACKUP_PLAN_ASSOCIATION
          ID of the Backup Plan Association or fully qualified identifier for
          the Backup Plan Association.

          To set the name attribute:
          + provide the argument backup_plan_association on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the Backup Plan Association.

          To set the location attribute:
          + provide the argument backup_plan_association on the command line
            with a fully specified name;
          + provide the argument --location on the command line.

       --workload-project=WORKLOAD_PROJECT
          Cloud project id for the Backup Plan Association.

          To set the workload-project attribute:
          + provide the argument backup_plan_association on the command line
            with a fully specified name;
          + provide the argument --workload-project on the command line;
          + provide the argument --project on the command line;
          + set the property core/project.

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
    Delete a specific backup plan association

NOTES
    These variants are also available:

        $ gcloud alpha backup-dr backup-plan-associations delete

        $ gcloud beta backup-dr backup-plan-associations delete
```

### gcloud backup-dr backup-plan-associations describe

Adapted (not in the official docs): in this help text, the `describe` example names the project of the backup plan association with the `WORKLOAD_PROJECT` placeholder (the project that `--workload-project` names in the examples that change it; it defaults to `--project`), and adds `--location=LOCATION`, which the SYNOPSIS requires with the short ID, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud backup-dr backup-plan-associations describe - show details of the
        backup plan association

SYNOPSIS
    gcloud backup-dr backup-plan-associations describe
        (BACKUP_PLAN_ASSOCIATION : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Show all configuration data associated with the specified backup plan
    association.

EXAMPLES
    To view details for backup plan association BACKUP_PLAN_ASSOCIATION, run:

        $ gcloud backup-dr backup-plan-associations describe \
            BACKUP_PLAN_ASSOCIATION \
            --project=WORKLOAD_PROJECT \
            --location=LOCATION

POSITIONAL ARGUMENTS
     Backup plan association resource - Name of the backup plan association to
     describe. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument backup_plan_association on the command line with
        a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       BACKUP_PLAN_ASSOCIATION
          ID of the backup_plan_association or fully qualified identifier for
          the backup_plan_association.

          To set the backup_plan_association attribute:
          + provide the argument backup_plan_association on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location ID of the resource.

          To set the location attribute:
          + provide the argument backup_plan_association on the command line
            with a fully specified name;
          + provide the argument --location on the command line.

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

        $ gcloud alpha backup-dr backup-plan-associations describe

        $ gcloud beta backup-dr backup-plan-associations describe
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud backup-dr backup-plan-associations describe BACKUP_PLAN_ASSOCIATION \
    --location=us-central1 \
    --project=WORKLOAD_PROJECT
```

### gcloud backup-dr backup-plan-associations fetch-for-resource-type

```text
NAME
    gcloud backup-dr backup-plan-associations fetch-for-resource-type - fetch
        Backup Plan Associations for a given resource type and location

SYNOPSIS
    gcloud backup-dr backup-plan-associations fetch-for-resource-type
        RESOURCE_TYPE --location=LOCATION [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Fetch Backup Plan Associations for a given resource type and location. List
    backup plan associations in a specified location and resource type in a
    project.

EXAMPLES
    To list backup plan associations for Cloud SQL with location us-central1,
    run:

        $ gcloud backup-dr backup-plan-associations \
            fetch-for-resource-type sqladmin.googleapis.com/Instance \
            --location="us-central1"

POSITIONAL ARGUMENTS
     RESOURCE_TYPE
        Resource type for which backup plan associations should be fetched.

        For example:
        * compute.<UNIVERSE_DOMAIN>/Instance for Compute Engine instances.
        * file.<UNIVERSE_DOMAIN>/Instance for Filestore instances.

REQUIRED FLAGS
     --location=LOCATION
        Location for which backup plan associations should be fetched.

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

BRIEF
    List backup plan associations in a specified location and resource type in
    a project.

NOTES
    These variants are also available:

        $ gcloud alpha backup-dr backup-plan-associations \
            fetch-for-resource-type

        $ gcloud beta backup-dr backup-plan-associations \
            fetch-for-resource-type
```

### gcloud backup-dr backup-plan-associations list

```text
NAME
    gcloud backup-dr backup-plan-associations list - list Backup and DR backup
        plan associations

SYNOPSIS
    gcloud backup-dr backup-plan-associations list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List backup plan associations in the project for a specified location.

EXAMPLES
    To list backup plan associations for all locations, run:

        $ gcloud backup-dr backup-plan-associations list

    To list backup plan associations in a location my-location, run:

        $ gcloud backup-dr backup-plan-associations list \
            --location=my-location

FLAGS
     Location resource - Location for which backup plan associations should be
     listed. This represents a Cloud resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * default is all locations with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line;
        * default is all locations .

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

        $ gcloud alpha backup-dr backup-plan-associations list

        $ gcloud beta backup-dr backup-plan-associations list
```

### gcloud backup-dr backup-plan-associations trigger-backup

Adapted (not in the official docs): in this help text, the `trigger-backup` example names the target project with the `PROJECT_ID` placeholder, and adds `--workload-project=WORKLOAD_PROJECT`, which names the project of the association explicitly (optional: it defaults to `--project`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud backup-dr backup-plan-associations trigger-backup - create an
        on-demand backup for a resource

SYNOPSIS
    gcloud backup-dr backup-plan-associations trigger-backup
        (BACKUP_PLAN_ASSOCIATION
          : --location=LOCATION --workload-project=WORKLOAD_PROJECT) [--async]
        [--labels=[KEY=VALUE,...]]
        [--backup-rule-id=BACKUP_RULE_ID
          | --custom-retention-days=CUSTOM_RETENTION_DAYS]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create an on-demand backup for a resource. Trigger an on demand backup for
    the given backup rule.

EXAMPLES
    To trigger an on demand backup for a backup plan association sample-bpa in
    project PROJECT_ID and location us-central1 with backup rule
    sample-backup-rule, run:

        $ gcloud backup-dr backup-plan-associations trigger-backup \
            sample-bpa --project=PROJECT_ID --location=us-central1 \
            --backup-rule-id=sample-backup-rule \
            --workload-project=WORKLOAD_PROJECT

POSITIONAL ARGUMENTS
     Backup Plan Association resource - Name of an existing backup plan
     association to use for creating an on-demand backup. The arguments in this
     group can be used to specify the attributes of this resource.

     This must be specified.

       BACKUP_PLAN_ASSOCIATION
          ID of the Backup Plan Association or fully qualified identifier for
          the Backup Plan Association.

          To set the name attribute:
          + provide the argument BACKUP_PLAN_ASSOCIATION on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the Backup Plan Association.

          To set the location attribute:
          + provide the argument BACKUP_PLAN_ASSOCIATION on the command line
            with a fully specified name;
          + provide the argument --location on the command line.

       --workload-project=WORKLOAD_PROJECT
          Cloud project id for the Backup Plan Association.

          To set the workload-project attribute:
          + provide the argument BACKUP_PLAN_ASSOCIATION on the command line
            with a fully specified name;
          + provide the argument --workload-project on the command line;
          + provide the argument --project on the command line;
          + set the property core/project.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is True. Enabled by default, use --no-async to
        disable.

     --labels=[KEY=VALUE,...]
        Labels to be applied to the backup.

     At most one of these can be specified:

       --backup-rule-id=BACKUP_RULE_ID
          Name of an existing backup rule to use for creating an on-demand
          backup.

       --custom-retention-days=CUSTOM_RETENTION_DAYS
          Duration for which backup data will be retained.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

BRIEF
    Create an on-demand backup.

NOTES
    These variants are also available:

        $ gcloud alpha backup-dr backup-plan-associations trigger-backup

        $ gcloud beta backup-dr backup-plan-associations trigger-backup
```

### gcloud backup-dr backup-plan-associations update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`WORKLOAD_PROJECT`), and adds `--location=LOCATION`, `--workload-project=WORKLOAD_PROJECT`, which names the project of the association explicitly (optional: it defaults to `--project`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud backup-dr backup-plan-associations update - update a specific backup
        plan within a backup plan association

SYNOPSIS
    gcloud backup-dr backup-plan-associations update
        (BACKUP_PLAN_ASSOCIATION
          : --location=LOCATION --workload-project=WORKLOAD_PROJECT)
        --backup-plan=BACKUP_PLAN [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a specific backup plan within a backup plan association.

EXAMPLES
    To update backup plan association sample-bpa in project PROJECT_ID and
    location us-central1 with backup plan sample-backup-plan in the same
    project and location, run:

        $ gcloud backup-dr backup-plan-associations update sample-bpa \
            --project=PROJECT_ID --location=us-central1 \
            --backup-plan=sample-backup-plan \
            --workload-project=WORKLOAD_PROJECT

    To update backup plan association sample-bpa-uri with backup plan
    sample-backup-plan-uri (using full URIs), run:

        $ gcloud backup-dr backup-plan-associations update sample-bpa-uri \
            --backup-plan=sample-backup-plan-uri \
            --project=PROJECT_ID \
            --location=LOCATION \
            --workload-project=WORKLOAD_PROJECT

    To update backup plan association sample-bpa in location us-central1 with
    backup plan sample-backup-plan-uri, run:

        $ gcloud backup-dr backup-plan-associations update sample-bpa \
            --location=us-central1 --backup-plan=sample-backup-plan-uri \
            --project=PROJECT_ID \
            --workload-project=WORKLOAD_PROJECT

    To update backup plan association sample-bpa in project workload-project
    and location us-central1 with backup plan sample-backup-plan in project
    PROJECT_ID, run:

        $ gcloud backup-dr backup-plan-associations update sample-bpa \
            --workload-project=WORKLOAD_PROJECT --location=us-central1 \
            --backup-plan=sample-backup-plan --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Backup Plan Association resource - Backup plan association to be updated.
     To update backup plan associations in a project that's different from the
     backup plan, use the --workload-project flag. The arguments in this group
     can be used to specify the attributes of this resource.

     This must be specified.

       BACKUP_PLAN_ASSOCIATION
          ID of the Backup Plan Association or fully qualified identifier for
          the Backup Plan Association.

          To set the name attribute:
          + provide the argument BACKUP_PLAN_ASSOCIATION on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the Backup Plan Association.

          To set the location attribute:
          + provide the argument BACKUP_PLAN_ASSOCIATION on the command line
            with a fully specified name;
          + provide the argument --location on the command line.

       --workload-project=WORKLOAD_PROJECT
          Cloud project id for the Backup Plan Association.

          To set the workload-project attribute:
          + provide the argument BACKUP_PLAN_ASSOCIATION on the command line
            with a fully specified name;
          + provide the argument --workload-project on the command line;
          + provide the argument --project on the command line;
          + set the property core/project.

REQUIRED FLAGS
     Backup Plan resource - Name of the specific backup plan to be applied to
     the backup plan association. E.g.,
     projects/sample-project/locations/us-central1/backupPlans/sample-backup-plan
     This represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --backup-plan on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument --backup-plan on the command line with a fully
        specified name;
      * provide the argument --location on the command line.

     This must be specified.

       --backup-plan=BACKUP_PLAN
          ID of the Backup Plan or fully qualified identifier for the Backup
          Plan.

          To set the name attribute:
          + provide the argument --backup-plan on the command line.

OPTIONAL FLAGS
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
    Update a specific backup plan within a backup plan association.

NOTES
    These variants are also available:

        $ gcloud alpha backup-dr backup-plan-associations update

        $ gcloud beta backup-dr backup-plan-associations update
```

### gcloud beta backup-dr backup-plan-associations create

```text
NAME
    gcloud beta backup-dr backup-plan-associations create - create a new backup
        plan association

SYNOPSIS
    gcloud beta backup-dr backup-plan-associations create
        (BACKUP_PLAN_ASSOCIATION
          : --location=LOCATION --workload-project=WORKLOAD_PROJECT)
        --backup-plan=BACKUP_PLAN --resource=RESOURCE
        --resource-type=RESOURCE_TYPE [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta backup-dr backup-plan-associations delete

```text
NAME
    gcloud beta backup-dr backup-plan-associations delete - delete the
        specified backup plan association

SYNOPSIS
    gcloud beta backup-dr backup-plan-associations delete
        (BACKUP_PLAN_ASSOCIATION
          : --location=LOCATION --workload-project=WORKLOAD_PROJECT) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta backup-dr backup-plan-associations describe

```text
NAME
    gcloud beta backup-dr backup-plan-associations describe - show details of
        the backup plan association

SYNOPSIS
    gcloud beta backup-dr backup-plan-associations describe
        (BACKUP_PLAN_ASSOCIATION : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta backup-dr backup-plan-associations fetch-for-resource-type

```text
NAME
    gcloud beta backup-dr backup-plan-associations fetch-for-resource-type -
        fetch Backup Plan Associations for a given resource type and location

SYNOPSIS
    gcloud beta backup-dr backup-plan-associations fetch-for-resource-type
        RESOURCE_TYPE --location=LOCATION [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta backup-dr backup-plan-associations list

```text
NAME
    gcloud beta backup-dr backup-plan-associations list - list Backup and DR
        backup plan associations

SYNOPSIS
    gcloud beta backup-dr backup-plan-associations list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta backup-dr backup-plan-associations trigger-backup

```text
NAME
    gcloud beta backup-dr backup-plan-associations trigger-backup - create an
        on-demand backup for a resource

SYNOPSIS
    gcloud beta backup-dr backup-plan-associations trigger-backup
        (BACKUP_PLAN_ASSOCIATION
          : --location=LOCATION --workload-project=WORKLOAD_PROJECT) [--async]
        [--labels=[KEY=VALUE,...]]
        [--backup-rule-id=BACKUP_RULE_ID
          | --custom-retention-days=CUSTOM_RETENTION_DAYS]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta backup-dr backup-plan-associations update

```text
NAME
    gcloud beta backup-dr backup-plan-associations update - update a specific
        backup plan within a backup plan association

SYNOPSIS
    gcloud beta backup-dr backup-plan-associations update
        (BACKUP_PLAN_ASSOCIATION
          : --location=LOCATION --workload-project=WORKLOAD_PROJECT)
        --backup-plan=BACKUP_PLAN [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha backup-dr backup-plan-associations create

```text
NAME
    gcloud alpha backup-dr backup-plan-associations create - create a new
        backup plan association

SYNOPSIS
    gcloud alpha backup-dr backup-plan-associations create
        (BACKUP_PLAN_ASSOCIATION
          : --location=LOCATION --workload-project=WORKLOAD_PROJECT)
        --backup-plan=BACKUP_PLAN --resource=RESOURCE
        --resource-type=RESOURCE_TYPE [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha backup-dr backup-plan-associations delete

```text
NAME
    gcloud alpha backup-dr backup-plan-associations delete - delete the
        specified backup plan association

SYNOPSIS
    gcloud alpha backup-dr backup-plan-associations delete
        (BACKUP_PLAN_ASSOCIATION
          : --location=LOCATION --workload-project=WORKLOAD_PROJECT) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha backup-dr backup-plan-associations describe

```text
NAME
    gcloud alpha backup-dr backup-plan-associations describe - show details of
        the backup plan association

SYNOPSIS
    gcloud alpha backup-dr backup-plan-associations describe
        (BACKUP_PLAN_ASSOCIATION : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha backup-dr backup-plan-associations fetch-for-resource-type

```text
NAME
    gcloud alpha backup-dr backup-plan-associations fetch-for-resource-type -
        fetch Backup Plan Associations for a given resource type and location

SYNOPSIS
    gcloud alpha backup-dr backup-plan-associations fetch-for-resource-type
        RESOURCE_TYPE --location=LOCATION [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha backup-dr backup-plan-associations list

```text
NAME
    gcloud alpha backup-dr backup-plan-associations list - list Backup and DR
        backup plan associations

SYNOPSIS
    gcloud alpha backup-dr backup-plan-associations list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha backup-dr backup-plan-associations trigger-backup

```text
NAME
    gcloud alpha backup-dr backup-plan-associations trigger-backup - create an
        on-demand backup for a resource

SYNOPSIS
    gcloud alpha backup-dr backup-plan-associations trigger-backup
        (BACKUP_PLAN_ASSOCIATION
          : --location=LOCATION --workload-project=WORKLOAD_PROJECT) [--async]
        [--labels=[KEY=VALUE,...]]
        [--backup-rule-id=BACKUP_RULE_ID
          | --custom-retention-days=CUSTOM_RETENTION_DAYS]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha backup-dr backup-plan-associations update

```text
NAME
    gcloud alpha backup-dr backup-plan-associations update - update a specific
        backup plan within a backup plan association

SYNOPSIS
    gcloud alpha backup-dr backup-plan-associations update
        (BACKUP_PLAN_ASSOCIATION
          : --location=LOCATION --workload-project=WORKLOAD_PROJECT)
        --backup-plan=BACKUP_PLAN [--async] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud backup-dr backup-plan-associations create` | `BACKUP_PLAN_ASSOCIATION` | POSITIONAL ARGUMENTS | ID of the Backup Plan Association or fully qualified identifier for the Backup Plan Association. |
| `gcloud backup-dr backup-plan-associations create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Backup Plan Association. |
| `gcloud backup-dr backup-plan-associations create` | `--workload-project=WORKLOAD_PROJECT` | POSITIONAL ARGUMENTS | Cloud project id for the Backup Plan Association. |
| `gcloud backup-dr backup-plan-associations create` | `--backup-plan=BACKUP_PLAN` | REQUIRED FLAGS | ID of the Backup Plan or fully qualified identifier for the Backup Plan. |
| `gcloud backup-dr backup-plan-associations create` | `--resource=RESOURCE` | REQUIRED FLAGS | The resource to which the backup plan is to be applied. |
| `gcloud backup-dr backup-plan-associations create` | `--resource-type=RESOURCE_TYPE` | REQUIRED FLAGS | Type of resource to which the backup plan should be applied. |
| `gcloud backup-dr backup-plan-associations create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud backup-dr backup-plan-associations delete` | `BACKUP_PLAN_ASSOCIATION` | POSITIONAL ARGUMENTS | ID of the Backup Plan Association or fully qualified identifier for the Backup Plan Association. |
| `gcloud backup-dr backup-plan-associations delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Backup Plan Association. |
| `gcloud backup-dr backup-plan-associations delete` | `--workload-project=WORKLOAD_PROJECT` | POSITIONAL ARGUMENTS | Cloud project id for the Backup Plan Association. |
| `gcloud backup-dr backup-plan-associations delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud backup-dr backup-plan-associations describe` | `BACKUP_PLAN_ASSOCIATION` | POSITIONAL ARGUMENTS | ID of the backup\_plan\_association or fully qualified identifier for the backup\_plan\_association. |
| `gcloud backup-dr backup-plan-associations describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location ID of the resource. |
| `gcloud backup-dr backup-plan-associations fetch-for-resource-type` | `RESOURCE_TYPE` | POSITIONAL ARGUMENTS | Resource type for which backup plan associations should be fetched. |
| `gcloud backup-dr backup-plan-associations fetch-for-resource-type` | `--location=LOCATION` | REQUIRED FLAGS | Location for which backup plan associations should be fetched. |
| `gcloud backup-dr backup-plan-associations fetch-for-resource-type` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud backup-dr backup-plan-associations fetch-for-resource-type` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud backup-dr backup-plan-associations fetch-for-resource-type` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud backup-dr backup-plan-associations fetch-for-resource-type` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud backup-dr backup-plan-associations fetch-for-resource-type` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud backup-dr backup-plan-associations list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud backup-dr backup-plan-associations list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud backup-dr backup-plan-associations list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud backup-dr backup-plan-associations list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud backup-dr backup-plan-associations list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud backup-dr backup-plan-associations list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud backup-dr backup-plan-associations trigger-backup` | `BACKUP_PLAN_ASSOCIATION` | POSITIONAL ARGUMENTS | ID of the Backup Plan Association or fully qualified identifier for the Backup Plan Association. |
| `gcloud backup-dr backup-plan-associations trigger-backup` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Backup Plan Association. |
| `gcloud backup-dr backup-plan-associations trigger-backup` | `--workload-project=WORKLOAD_PROJECT` | POSITIONAL ARGUMENTS | Cloud project id for the Backup Plan Association. |
| `gcloud backup-dr backup-plan-associations trigger-backup` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud backup-dr backup-plan-associations trigger-backup` | `--labels=[KEY=VALUE,...]` | FLAGS | Labels to be applied to the backup. |
| `gcloud backup-dr backup-plan-associations trigger-backup` | `--backup-rule-id=BACKUP_RULE_ID` | FLAGS | Name of an existing backup rule to use for creating an on-demand backup. |
| `gcloud backup-dr backup-plan-associations trigger-backup` | `--custom-retention-days=CUSTOM_RETENTION_DAYS` | FLAGS | Duration for which backup data will be retained. |
| `gcloud backup-dr backup-plan-associations update` | `BACKUP_PLAN_ASSOCIATION` | POSITIONAL ARGUMENTS | ID of the Backup Plan Association or fully qualified identifier for the Backup Plan Association. |
| `gcloud backup-dr backup-plan-associations update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Backup Plan Association. |
| `gcloud backup-dr backup-plan-associations update` | `--workload-project=WORKLOAD_PROJECT` | POSITIONAL ARGUMENTS | Cloud project id for the Backup Plan Association. |
| `gcloud backup-dr backup-plan-associations update` | `--backup-plan=BACKUP_PLAN` | REQUIRED FLAGS | ID of the Backup Plan or fully qualified identifier for the Backup Plan. |
| `gcloud backup-dr backup-plan-associations update` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `trigger-backup` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or generic names (`workload-project`) are written as placeholders (`WORKLOAD_PROJECT`), also in their descriptions. Examples that omit the `--location` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`. `--workload-project` is optional: the `workload-project` attribute defaults to `--project` (or `core/project`), so it is needed only when the association is in a project other than the one `--project` names (the project of the backup plan); the examples here add `--workload-project=WORKLOAD_PROJECT` to make that project explicit, and you can drop it when it is the same as `--project`.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs; in this group the project of the association, `WORKLOAD_PROJECT`), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it. Those that omit the `--location` that the SYNOPSIS requires with the short ID (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `describe` example passes only `BACKUP_PLAN_ASSOCIATION`; the SYNOPSIS also requires `--location` for the resource (no property sets it), and gcloud 593.0.0 fails with "Error parsing [backup_plan_association]" without it, so the runnable form uses `--location=us-central1` for the `--location=LOCATION` of the help text above.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the create example omits `--resource-type`, which the SYNOPSIS and REQUIRED FLAGS list as required; the runnable form adds `--resource-type=compute.googleapis.com/Instance` (a Compute Engine instance; replace `sample-resource-uri` with that instance's resource name, or use `file.googleapis.com/Instance` and so on for other resource types).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/backup-dr/backup-plan-associations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
