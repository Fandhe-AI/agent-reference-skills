---
source: https://docs.cloud.google.com/sdk/gcloud/reference/backup-dr/restore-templates
---

# gcloud backup-dr restore-templates

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud backup-dr restore-templates create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`BACKUP_VAULT_ID`, `DATA_SOURCE_ID`); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud backup-dr restore-templates create - create a Restore Template

SYNOPSIS
    gcloud backup-dr restore-templates create
        (RESTORE_TEMPLATE : --location=LOCATION) --data-source=DATA_SOURCE
        --resource-type=RESOURCE_TYPE --restore-properties=RESTORE_PROPERTIES
        [--async] [--description=DESCRIPTION] [--labels=[KEY=VALUE,...]]
        [--post-restore-cloud-run-job=POST_RESTORE_CLOUD_RUN_JOB
          --post-restore-timeout=POST_RESTORE_TIMEOUT]
        [--pre-restore-cloud-run-job=PRE_RESTORE_CLOUD_RUN_JOB
          --pre-restore-timeout=PRE_RESTORE_TIMEOUT]
        [--verification-cloud-run-job=VERIFICATION_CLOUD_RUN_JOB
          --verification-timeout=VERIFICATION_TIMEOUT] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a Restore Template.

EXAMPLES
    To create a restore template my-template in location us-central1 for a
    Compute Engine instance, run:

        $ gcloud backup-dr restore-templates create my-template \
            --location=us-central1 \
            --resource-type="compute.googleapis.com/Instance" \
            --data-source="projects/PROJECT_ID/locations/us-central1/backupVaults/BACKUP_VAULT_ID/dataSources/DATA_SOURCE_ID" \
            --restore-properties='{"project": "PROJECT_ID", "zone":
         "us-central1-a", "resource": {"name": "test-vm-{EXECUTION_ID}"}}' \
            --project=PROJECT_ID

    To create a restore template my-template from a restore properties file,
    run:

        $ gcloud backup-dr restore-templates create my-template \
            --location=us-central1 \
            --resource-type="compute.googleapis.com/Instance" \
            --data-source="projects/PROJECT_ID/locations/us-central1/backupVaults/BACKUP_VAULT_ID/dataSources/DATA_SOURCE_ID" \
            --restore-properties=path/to/restore_properties.json \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Restore Template resource - to create The arguments in this group can be
     used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument restore_template on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       RESTORE_TEMPLATE
          ID of the Restore Template or fully qualified identifier for the
          Restore Template.

          To set the name attribute:
          + provide the argument restore_template on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the Restore Template.

          To set the location attribute:
          + provide the argument restore_template on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     --data-source=DATA_SOURCE
        The full resource name of the DataSource from which backups will be
        selected. Format:
        projects/{project}/locations/{location}/backupVaults/{vault}/dataSources/{dataSource}

     --resource-type=RESOURCE_TYPE
        The type of the Google Cloud resource (e.g.,
        compute.googleapis.com/Instance).

     --restore-properties=RESTORE_PROPERTIES
        Defines the target environment and configuration for restoring the
        resource. Accepts either an inline JSON or YAML string or a path to a
        JSON or YAML file containing the properties.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is True. Enabled by default, use --no-async to
        disable.

     --description=DESCRIPTION
        Description of the restore template.

     --labels=[KEY=VALUE,...]
        Optional resource labels to represent metadata provided by the user.

     Post-restore hook configuration.

     --post-restore-cloud-run-job=POST_RESTORE_CLOUD_RUN_JOB
        The Cloud Run job to execute after the restore operation. Format:
        projects/{project}/locations/{location}/jobs/{job}

     --post-restore-timeout=POST_RESTORE_TIMEOUT
        Timeout for the post-restore hook (e.g., 600s). Must be specified with
        --post-restore-cloud-run-job.

     Pre-restore hook configuration.

     --pre-restore-cloud-run-job=PRE_RESTORE_CLOUD_RUN_JOB
        The Cloud Run job to execute before the restore operation. Format:
        projects/{project}/locations/{location}/jobs/{job}

     --pre-restore-timeout=PRE_RESTORE_TIMEOUT
        Timeout for the pre-restore hook (e.g., 300s). Must be specified with
        --pre-restore-cloud-run-job.

     Verification hook configuration.

     --verification-cloud-run-job=VERIFICATION_CLOUD_RUN_JOB
        The Cloud Run job to execute to verify the restored workload. Format:
        projects/{project}/locations/{location}/jobs/{job}

     --verification-timeout=VERIFICATION_TIMEOUT
        Timeout for the verification hook (e.g., 300s). Must be specified with
        --verification-cloud-run-job.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

BRIEF
    Create a restore template.

NOTES
    These variants are also available:

        $ gcloud alpha backup-dr restore-templates create

        $ gcloud beta backup-dr restore-templates create
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud backup-dr restore-templates create my-template \
    --location=us-central1 \
    --resource-type="compute.googleapis.com/Instance" \
    --data-source="projects/PROJECT_ID/locations/us-central1/backupVaults/BACKUP_VAULT_ID/dataSources/DATA_SOURCE_ID" \
    --restore-properties='{"project": "PROJECT_ID", "zone": "us-central1-a", "resource": {"name": "test-vm-{EXECUTION_ID}"}}' \
    --project=PROJECT_ID

gcloud backup-dr restore-templates create my-template \
    --location=us-central1 \
    --resource-type="compute.googleapis.com/Instance" \
    --data-source="projects/PROJECT_ID/locations/us-central1/backupVaults/BACKUP_VAULT_ID/dataSources/DATA_SOURCE_ID" \
    --restore-properties=path/to/restore_properties.json \
    --project=PROJECT_ID
```

### gcloud backup-dr restore-templates delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`RESTORE_TEMPLATE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud backup-dr restore-templates delete - delete a Restore Template

SYNOPSIS
    gcloud backup-dr restore-templates delete
        (RESTORE_TEMPLATE : --location=LOCATION) [--async] [--force]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Restore Template.

EXAMPLES
    To delete a restore template with id RESTORE_TEMPLATE_ID in location us-central1,
    run:

        $ gcloud backup-dr restore-templates delete RESTORE_TEMPLATE_ID \
            --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Restore Template resource - to delete The arguments in this group can be
     used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument restore_template on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       RESTORE_TEMPLATE
          ID of the Restore Template or fully qualified identifier for the
          Restore Template.

          To set the name attribute:
          + provide the argument restore_template on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the Restore Template.

          To set the location attribute:
          + provide the argument restore_template on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is True. Enabled by default, use --no-async to
        disable.

     --force
        If set, any child RestoreTemplateExecutions will also be deleted.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

BRIEF
    Delete a restore template.

NOTES
    These variants are also available:

        $ gcloud alpha backup-dr restore-templates delete

        $ gcloud beta backup-dr restore-templates delete
```

### gcloud backup-dr restore-templates describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`RESTORE_TEMPLATE_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud backup-dr restore-templates describe - show details of the restore
        template

SYNOPSIS
    gcloud backup-dr restore-templates describe
        (RESTORE_TEMPLATE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Show all configuration data associated with the specified restore template.

EXAMPLES
    To view details for restore template RESTORE_TEMPLATE_ID in location us-central1,
    run:

        $ gcloud backup-dr restore-templates describe RESTORE_TEMPLATE_ID \
            --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Restore template resource - Name of the restore template to describe. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument restore_template on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       RESTORE_TEMPLATE
          ID of the restore_template or fully qualified identifier for the
          restore_template.

          To set the restore_template attribute:
          + provide the argument restore_template on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location ID of the resource.

          To set the location attribute:
          + provide the argument restore_template on the command line with a
            fully specified name;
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

        $ gcloud alpha backup-dr restore-templates describe

        $ gcloud beta backup-dr restore-templates describe
```

### gcloud backup-dr restore-templates list

```text
NAME
    gcloud backup-dr restore-templates list - list Cloud Backup and DR restore
        templates

SYNOPSIS
    gcloud backup-dr restore-templates list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List restore templates in the project.

EXAMPLES
    To list restore templates for all locations, run:

        $ gcloud backup-dr restore-templates list

    To list restore templates in location us-central1, run:

        $ gcloud backup-dr restore-templates list --location=us-central1

FLAGS
     Location resource - Location to list restore templates from. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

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

        $ gcloud alpha backup-dr restore-templates list

        $ gcloud beta backup-dr restore-templates list
```

### gcloud backup-dr restore-templates run

Adapted (not in the official docs): in this help text, the `run` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`RESTORE_TEMPLATE_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud backup-dr restore-templates run - run a Restore Template

SYNOPSIS
    gcloud backup-dr restore-templates run
        (RESTORE_TEMPLATE : --location=LOCATION) [--async] [--backup=BACKUP]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Run a Restore Template.

EXAMPLES
    To run a restore template RESTORE_TEMPLATE_ID in location us-central1, run:

        $ gcloud backup-dr restore-templates run RESTORE_TEMPLATE_ID \
            --location=us-central1 \
            --project=PROJECT_ID

    To run with a specific backup:

        $ gcloud backup-dr restore-templates run RESTORE_TEMPLATE_ID \
            --location=us-central1 \
            --backup="projects/p/locations/l/backupVaults/v/dataSources/ds/backups/b" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Restore Template resource - to run The arguments in this group can be used
     to specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument restore_template on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       RESTORE_TEMPLATE
          ID of the Restore Template or fully qualified identifier for the
          Restore Template.

          To set the name attribute:
          + provide the argument restore_template on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the Restore Template.

          To set the location attribute:
          + provide the argument restore_template on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is True. Enabled by default, use --no-async to
        disable.

     --backup=BACKUP
        The resource name of a specific Backup to restore from. If omitted, the
        latest backup matching the template's backup selection configuration
        will be used. Format:
        projects/{project}/locations/{location}/backupVaults/{vault}/dataSources/{dataSource}/backups/{backup}

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

BRIEF
    Run a restore template on-demand.

NOTES
    These variants are also available:

        $ gcloud alpha backup-dr restore-templates run

        $ gcloud beta backup-dr restore-templates run
```

### gcloud backup-dr restore-templates update

Adapted (not in the official docs): in this help text, the `--clear-labels` examples in the flag descriptions add the arguments that the SYNOPSIS requires and the target project (`RESTORE_TEMPLATE_ID --location=LOCATION --project=PROJECT_ID`); the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`RESTORE_TEMPLATE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud backup-dr restore-templates update - update a Restore Template

SYNOPSIS
    gcloud backup-dr restore-templates update
        (RESTORE_TEMPLATE : --location=LOCATION) [--async]
        [--description=DESCRIPTION] [--restore-properties=RESTORE_PROPERTIES]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--post-restore-cloud-run-job=POST_RESTORE_CLOUD_RUN_JOB
          --post-restore-timeout=POST_RESTORE_TIMEOUT]
        [--pre-restore-cloud-run-job=PRE_RESTORE_CLOUD_RUN_JOB
          --pre-restore-timeout=PRE_RESTORE_TIMEOUT]
        [--verification-cloud-run-job=VERIFICATION_CLOUD_RUN_JOB
          --verification-timeout=VERIFICATION_TIMEOUT] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a Restore Template.

EXAMPLES
    To update a restore template RESTORE_TEMPLATE_ID with a new description, run:

        $ gcloud backup-dr restore-templates update RESTORE_TEMPLATE_ID \
            --location=us-central1 --description="Updated template" \
            --project=PROJECT_ID

    To update the restore properties of a restore template RESTORE_TEMPLATE_ID from a
    file, run:

        $ gcloud backup-dr restore-templates update RESTORE_TEMPLATE_ID \
            --location=us-central1 \
            --restore-properties=path/to/restore_properties.json \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Restore Template resource - to update The arguments in this group can be
     used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument restore_template on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       RESTORE_TEMPLATE
          ID of the Restore Template or fully qualified identifier for the
          Restore Template.

          To set the name attribute:
          + provide the argument restore_template on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the Restore Template.

          To set the location attribute:
          + provide the argument restore_template on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is True. Enabled by default, use --no-async to
        disable.

     --description=DESCRIPTION
        Description of the restore template.

     --restore-properties=RESTORE_PROPERTIES
        Defines the target environment and configuration for restoring the
        resource. Accepts either an inline JSON or YAML string or a path to a
        JSON or YAML file containing the properties.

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

              $ gcloud backup-dr restore-templates update RESTORE_TEMPLATE_ID --location=LOCATION --project=PROJECT_ID --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud backup-dr restore-templates update RESTORE_TEMPLATE_ID --location=LOCATION --project=PROJECT_ID --clear-labels \
                --update-labels foo=bar,baz=qux

       --remove-labels=[KEY,...]
          List of label keys to remove. If a label does not exist it is
          silently ignored. If --update-labels is also specified then
          --update-labels is applied first.

     Post-restore hook configuration.

     --post-restore-cloud-run-job=POST_RESTORE_CLOUD_RUN_JOB
        The Cloud Run job to execute after the restore operation. Format:
        projects/{project}/locations/{location}/jobs/{job}

     --post-restore-timeout=POST_RESTORE_TIMEOUT
        Timeout for the post-restore hook (e.g., 600s). Must be specified with
        --post-restore-cloud-run-job.

     Pre-restore hook configuration.

     --pre-restore-cloud-run-job=PRE_RESTORE_CLOUD_RUN_JOB
        The Cloud Run job to execute before the restore operation. Format:
        projects/{project}/locations/{location}/jobs/{job}

     --pre-restore-timeout=PRE_RESTORE_TIMEOUT
        Timeout for the pre-restore hook (e.g., 300s). Must be specified with
        --pre-restore-cloud-run-job.

     Verification hook configuration.

     --verification-cloud-run-job=VERIFICATION_CLOUD_RUN_JOB
        The Cloud Run job to execute to verify the restored workload. Format:
        projects/{project}/locations/{location}/jobs/{job}

     --verification-timeout=VERIFICATION_TIMEOUT
        Timeout for the verification hook (e.g., 300s). Must be specified with
        --verification-cloud-run-job.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

BRIEF
    Update a restore template.

NOTES
    These variants are also available:

        $ gcloud alpha backup-dr restore-templates update

        $ gcloud beta backup-dr restore-templates update
```

### gcloud beta backup-dr restore-templates create

```text
NAME
    gcloud beta backup-dr restore-templates create - create a Restore Template

SYNOPSIS
    gcloud beta backup-dr restore-templates create
        (RESTORE_TEMPLATE : --location=LOCATION) --data-source=DATA_SOURCE
        --resource-type=RESOURCE_TYPE --restore-properties=RESTORE_PROPERTIES
        [--async] [--description=DESCRIPTION] [--labels=[KEY=VALUE,...]]
        [--post-restore-cloud-run-job=POST_RESTORE_CLOUD_RUN_JOB
          --post-restore-timeout=POST_RESTORE_TIMEOUT]
        [--pre-restore-cloud-run-job=PRE_RESTORE_CLOUD_RUN_JOB
          --pre-restore-timeout=PRE_RESTORE_TIMEOUT]
        [--verification-cloud-run-job=VERIFICATION_CLOUD_RUN_JOB
          --verification-timeout=VERIFICATION_TIMEOUT] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta backup-dr restore-templates delete

```text
NAME
    gcloud beta backup-dr restore-templates delete - delete a Restore Template

SYNOPSIS
    gcloud beta backup-dr restore-templates delete
        (RESTORE_TEMPLATE : --location=LOCATION) [--async] [--force]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta backup-dr restore-templates describe

```text
NAME
    gcloud beta backup-dr restore-templates describe - show details of the
        restore template

SYNOPSIS
    gcloud beta backup-dr restore-templates describe
        (RESTORE_TEMPLATE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta backup-dr restore-templates list

```text
NAME
    gcloud beta backup-dr restore-templates list - list Cloud Backup and DR
        restore templates

SYNOPSIS
    gcloud beta backup-dr restore-templates list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta backup-dr restore-templates run

```text
NAME
    gcloud beta backup-dr restore-templates run - run a Restore Template

SYNOPSIS
    gcloud beta backup-dr restore-templates run
        (RESTORE_TEMPLATE : --location=LOCATION) [--async] [--backup=BACKUP]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta backup-dr restore-templates update

```text
NAME
    gcloud beta backup-dr restore-templates update - update a Restore Template

SYNOPSIS
    gcloud beta backup-dr restore-templates update
        (RESTORE_TEMPLATE : --location=LOCATION) [--async]
        [--description=DESCRIPTION] [--restore-properties=RESTORE_PROPERTIES]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--post-restore-cloud-run-job=POST_RESTORE_CLOUD_RUN_JOB
          --post-restore-timeout=POST_RESTORE_TIMEOUT]
        [--pre-restore-cloud-run-job=PRE_RESTORE_CLOUD_RUN_JOB
          --pre-restore-timeout=PRE_RESTORE_TIMEOUT]
        [--verification-cloud-run-job=VERIFICATION_CLOUD_RUN_JOB
          --verification-timeout=VERIFICATION_TIMEOUT] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha backup-dr restore-templates create

```text
NAME
    gcloud alpha backup-dr restore-templates create - create a Restore Template

SYNOPSIS
    gcloud alpha backup-dr restore-templates create
        (RESTORE_TEMPLATE : --location=LOCATION) --data-source=DATA_SOURCE
        --resource-type=RESOURCE_TYPE --restore-properties=RESTORE_PROPERTIES
        [--async] [--description=DESCRIPTION] [--labels=[KEY=VALUE,...]]
        [--post-restore-cloud-run-job=POST_RESTORE_CLOUD_RUN_JOB
          --post-restore-timeout=POST_RESTORE_TIMEOUT]
        [--pre-restore-cloud-run-job=PRE_RESTORE_CLOUD_RUN_JOB
          --pre-restore-timeout=PRE_RESTORE_TIMEOUT]
        [--verification-cloud-run-job=VERIFICATION_CLOUD_RUN_JOB
          --verification-timeout=VERIFICATION_TIMEOUT] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha backup-dr restore-templates delete

```text
NAME
    gcloud alpha backup-dr restore-templates delete - delete a Restore Template

SYNOPSIS
    gcloud alpha backup-dr restore-templates delete
        (RESTORE_TEMPLATE : --location=LOCATION) [--async] [--force]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha backup-dr restore-templates describe

```text
NAME
    gcloud alpha backup-dr restore-templates describe - show details of the
        restore template

SYNOPSIS
    gcloud alpha backup-dr restore-templates describe
        (RESTORE_TEMPLATE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha backup-dr restore-templates list

```text
NAME
    gcloud alpha backup-dr restore-templates list - list Cloud Backup and DR
        restore templates

SYNOPSIS
    gcloud alpha backup-dr restore-templates list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha backup-dr restore-templates run

```text
NAME
    gcloud alpha backup-dr restore-templates run - run a Restore Template

SYNOPSIS
    gcloud alpha backup-dr restore-templates run
        (RESTORE_TEMPLATE : --location=LOCATION) [--async] [--backup=BACKUP]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha backup-dr restore-templates update

```text
NAME
    gcloud alpha backup-dr restore-templates update - update a Restore Template

SYNOPSIS
    gcloud alpha backup-dr restore-templates update
        (RESTORE_TEMPLATE : --location=LOCATION) [--async]
        [--description=DESCRIPTION] [--restore-properties=RESTORE_PROPERTIES]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--post-restore-cloud-run-job=POST_RESTORE_CLOUD_RUN_JOB
          --post-restore-timeout=POST_RESTORE_TIMEOUT]
        [--pre-restore-cloud-run-job=PRE_RESTORE_CLOUD_RUN_JOB
          --pre-restore-timeout=PRE_RESTORE_TIMEOUT]
        [--verification-cloud-run-job=VERIFICATION_CLOUD_RUN_JOB
          --verification-timeout=VERIFICATION_TIMEOUT] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud backup-dr restore-templates create` | `RESTORE_TEMPLATE` | POSITIONAL ARGUMENTS | ID of the Restore Template or fully qualified identifier for the Restore Template. |
| `gcloud backup-dr restore-templates create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Restore Template. |
| `gcloud backup-dr restore-templates create` | `--data-source=DATA_SOURCE` | REQUIRED FLAGS | The full resource name of the DataSource from which backups will be selected. |
| `gcloud backup-dr restore-templates create` | `--resource-type=RESOURCE_TYPE` | REQUIRED FLAGS | The type of the Google Cloud resource (e.g., compute.googleapis.com/Instance). |
| `gcloud backup-dr restore-templates create` | `--restore-properties=RESTORE_PROPERTIES` | REQUIRED FLAGS | Defines the target environment and configuration for restoring the resource. |
| `gcloud backup-dr restore-templates create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud backup-dr restore-templates create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Description of the restore template. |
| `gcloud backup-dr restore-templates create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | Optional resource labels to represent metadata provided by the user. |
| `gcloud backup-dr restore-templates create` | `--post-restore-cloud-run-job=POST_RESTORE_CLOUD_RUN_JOB` | OPTIONAL FLAGS | The Cloud Run job to execute after the restore operation. |
| `gcloud backup-dr restore-templates create` | `--post-restore-timeout=POST_RESTORE_TIMEOUT` | OPTIONAL FLAGS | Timeout for the post-restore hook (e.g., 600s). |
| `gcloud backup-dr restore-templates create` | `--pre-restore-cloud-run-job=PRE_RESTORE_CLOUD_RUN_JOB` | OPTIONAL FLAGS | The Cloud Run job to execute before the restore operation. |
| `gcloud backup-dr restore-templates create` | `--pre-restore-timeout=PRE_RESTORE_TIMEOUT` | OPTIONAL FLAGS | Timeout for the pre-restore hook (e.g., 300s). |
| `gcloud backup-dr restore-templates create` | `--verification-cloud-run-job=VERIFICATION_CLOUD_RUN_JOB` | OPTIONAL FLAGS | The Cloud Run job to execute to verify the restored workload. |
| `gcloud backup-dr restore-templates create` | `--verification-timeout=VERIFICATION_TIMEOUT` | OPTIONAL FLAGS | Timeout for the verification hook (e.g., 300s). |
| `gcloud backup-dr restore-templates delete` | `RESTORE_TEMPLATE` | POSITIONAL ARGUMENTS | ID of the Restore Template or fully qualified identifier for the Restore Template. |
| `gcloud backup-dr restore-templates delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Restore Template. |
| `gcloud backup-dr restore-templates delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud backup-dr restore-templates delete` | `--force` | FLAGS | If set, any child RestoreTemplateExecutions will also be deleted. |
| `gcloud backup-dr restore-templates describe` | `RESTORE_TEMPLATE` | POSITIONAL ARGUMENTS | ID of the restore\_template or fully qualified identifier for the restore\_template. |
| `gcloud backup-dr restore-templates describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location ID of the resource. |
| `gcloud backup-dr restore-templates list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud backup-dr restore-templates list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud backup-dr restore-templates list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud backup-dr restore-templates list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud backup-dr restore-templates list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud backup-dr restore-templates list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud backup-dr restore-templates run` | `RESTORE_TEMPLATE` | POSITIONAL ARGUMENTS | ID of the Restore Template or fully qualified identifier for the Restore Template. |
| `gcloud backup-dr restore-templates run` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Restore Template. |
| `gcloud backup-dr restore-templates run` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud backup-dr restore-templates run` | `--backup=BACKUP` | FLAGS | The resource name of a specific Backup to restore from. |
| `gcloud backup-dr restore-templates update` | `RESTORE_TEMPLATE` | POSITIONAL ARGUMENTS | ID of the Restore Template or fully qualified identifier for the Restore Template. |
| `gcloud backup-dr restore-templates update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Restore Template. |
| `gcloud backup-dr restore-templates update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud backup-dr restore-templates update` | `--description=DESCRIPTION` | FLAGS | Description of the restore template. |
| `gcloud backup-dr restore-templates update` | `--restore-properties=RESTORE_PROPERTIES` | FLAGS | Defines the target environment and configuration for restoring the resource. |
| `gcloud backup-dr restore-templates update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud backup-dr restore-templates update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud backup-dr restore-templates update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |
| `gcloud backup-dr restore-templates update` | `--post-restore-cloud-run-job=POST_RESTORE_CLOUD_RUN_JOB` | FLAGS | The Cloud Run job to execute after the restore operation. |
| `gcloud backup-dr restore-templates update` | `--post-restore-timeout=POST_RESTORE_TIMEOUT` | FLAGS | Timeout for the post-restore hook (e.g., 600s). |
| `gcloud backup-dr restore-templates update` | `--pre-restore-cloud-run-job=PRE_RESTORE_CLOUD_RUN_JOB` | FLAGS | The Cloud Run job to execute before the restore operation. |
| `gcloud backup-dr restore-templates update` | `--pre-restore-timeout=PRE_RESTORE_TIMEOUT` | FLAGS | Timeout for the pre-restore hook (e.g., 300s). |
| `gcloud backup-dr restore-templates update` | `--verification-cloud-run-job=VERIFICATION_CLOUD_RUN_JOB` | FLAGS | The Cloud Run job to execute to verify the restored workload. |
| `gcloud backup-dr restore-templates update` | `--verification-timeout=VERIFICATION_TIMEOUT` | FLAGS | Timeout for the verification hook (e.g., 300s). |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `run` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`BACKUP_VAULT_ID`, `DATA_SOURCE_ID`, `RESTORE_TEMPLATE_ID`), also in their descriptions.
- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud backup-dr restore-templates update` (added: `RESTORE_TEMPLATE_ID --location=LOCATION --project=PROJECT_ID`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/backup-dr/restore-templates (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
