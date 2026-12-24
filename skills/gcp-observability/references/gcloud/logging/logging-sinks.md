---
source: https://docs.cloud.google.com/sdk/gcloud/reference/logging/sinks
---

# gcloud logging sinks

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud logging sinks create

Adapted (not in the official docs): in this help text, the `create` example names the source project with the `PROJECT_ID` placeholder, the destination project of the log bucket with `DESTINATION_PROJECT_ID`, and the existing resources with placeholders (`BUCKET_ID`); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud logging sinks create - create a log sink

SYNOPSIS
    gcloud logging sinks create SINK_NAME DESTINATION
        [--custom-writer-identity=SERVICE_ACCOUNT_EMAIL]
        [--description=DESCRIPTION] [--disabled]
        [--exclusion=[description=DESCRIPTION],
          [disabled=DISABLED],[filter=FILTER],[name=NAME]] [--include-children]
        [--intercept-children] [--log-filter=LOG_FILTER]
        [--use-partitioned-tables]
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a log sink used to route log entries to a destination. The sink
    routes all log entries that match its --log-filter flag.

    An empty filter matches all logs.

    Detailed information about filters can be found at:
    https://cloud.google.com/logging/docs/view/logging-query-language

    The sink's destination can be a Cloud Logging log bucket, a Cloud Storage
    bucket, a BigQuery dataset, a Cloud Pub/Sub topic, or a Google Cloud
    project.

    The destination must already exist.

    If creating a log sink to route logs to a destination outside of Cloud
    Logging or to a Cloud Logging log bucket in another project, the log sink's
    service account must be granted permission to write to the destination.

    For more information about destination permissions, see:
    https://cloud.google.com/logging/docs/export/configure_export_v2#dest-auth

    Matching log entries are routed to the destination after the sink is
    created.

EXAMPLES
    To route all Google Compute Engine logs to BigQuery, run:

        $ gcloud logging sinks create my-bq-sink \
            bigquery.googleapis.com/projects/PROJECT_ID/datasets/my_dataset --log-filter='resource.type="gce_instance"' \
            --project=PROJECT_ID

    To route "syslog" from App Engine Flexible to a Cloud Storage bucket, run:

        $ gcloud logging sinks create my-gcs-sink \
            storage.googleapis.com/my-bucket \
            --log-filter='logName="projects/PROJECT_ID/appengine.googleapis.com%2Fsyslog"' \
            --project=PROJECT_ID

    To route Google App Engine logs with ERROR severity, run:

        $ gcloud logging sinks create my-error-logs \
            bigquery.googleapis.com/projects/PROJECT_ID/datasets/my_dataset --log-filter='resource.type="gae_app" AND severity=ERROR' \
            --project=PROJECT_ID

    To route all logs to a log bucket in a different project, run:

        $ gcloud logging sinks create my-sink \
            logging.googleapis.com/projects/DESTINATION_PROJECT_ID/locations/global/buckets/BUCKET_ID \
            --project=PROJECT_ID

    To route all logs to another project, run:

        $ gcloud logging sinks create my-sink \
            logging.googleapis.com/projects/my-destination-project \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     SINK_NAME
        The name for the sink.

     DESTINATION
        The destination for the sink.

FLAGS
     --custom-writer-identity=SERVICE_ACCOUNT_EMAIL
        Writer identity for the sink. This flag can only be used if the
        destination is a log bucket in a different project. The writer identity
        is automatically generated when it is not provided for a sink.

     --description=DESCRIPTION
        Description of the sink.

     --disabled
        Sink will be disabled. Disabled sinks do not export logs.

     --exclusion=[description=DESCRIPTION],[disabled=DISABLED],[filter=FILTER],[name=NAME]
        Specify an exclusion filter for a log entry that is not to be exported.
        This flag can be repeated.

        The name and filter attributes are required. The following keys are
        accepted:

         name
            An identifier, such as load-balancer-exclusion. Identifiers are
            limited to 100 characters and can include only letters, digits,
            underscores, hyphens, and periods.

         description
            A description of this exclusion.

         filter
            An advanced log filter that matches the log entries to be excluded.

         disabled
            If this exclusion should be disabled and not exclude the log
            entries.

     --include-children
        Whether to export log entries from all child projects and folders. Only
        applies to sinks for organizations and folders. To filter for a
        specific log across child resources, use the log_id function
        (https://cloud.google.com/logging/docs/view/logging-query-language#log_id).

     --intercept-children
        Whether to intercept log entries from all child projects and folders.
        Only applies to sinks for organizations and folders. To filter for a
        specific log across child resources, use the log_id function
        (https://cloud.google.com/logging/docs/view/logging-query-language#log_id).

     --log-filter=LOG_FILTER
        A filter expression for the sink. If present, the filter specifies
        which log entries to export.

     Settings for sink exporting data to BigQuery.

     --use-partitioned-tables
        If specified, use BigQuery's partitioned tables. By default, Logging
        creates dated tables based on the log entries' timestamps, e.g.
        'syslog_20170523'. Partitioned tables remove the suffix and special
        query syntax
        (https://cloud.google.com/bigquery/docs/querying-partitioned-tables)
        must be used.

     At most one of these can be specified:

       --billing-account=BILLING_ACCOUNT_ID
          Billing account of the sink to create.

       --folder=FOLDER_ID
          Folder of the sink to create.

       --organization=ORGANIZATION_ID
          Organization of the sink to create.

       --project=PROJECT_ID
          Project of the sink to create.

          The Google Cloud project ID to use for this invocation. If omitted,
          then the current project is assumed; the current project can be
          listed using gcloud config list --format='text(core.project)' and can
          be set using gcloud config set project PROJECTID.

          --project and its fallback core/project property play two roles in
          the invocation: they specify both the project of the resource to
          operate on, and the project for API enablement checks, quota, and
          billing. To specify a different project for quota and billing, use
          the --billing-project flag or the billing/quota_project property.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha logging sinks create

        $ gcloud beta logging sinks create
```

### gcloud logging sinks delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SINK_NAME_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud logging sinks delete - delete a sink

SYNOPSIS
    gcloud logging sinks delete SINK_NAME
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a sink and halt the export of log entries associated with that sink.
    Deleting a sink does not affect log entries already exported through the
    deleted sink, and will not affect other sinks that are exporting the same
    log(s).

EXAMPLES
    To delete a sync 'my-bq-sync':

        $ gcloud logging sinks delete SINK_NAME_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     SINK_NAME
        The name of the sink to delete.

FLAGS
     At most one of these can be specified:

       --billing-account=BILLING_ACCOUNT_ID
          Billing account of the sink to delete.

       --folder=FOLDER_ID
          Folder of the sink to delete.

       --organization=ORGANIZATION_ID
          Organization of the sink to delete.

       --project=PROJECT_ID
          Project of the sink to delete.

          The Google Cloud project ID to use for this invocation. If omitted,
          then the current project is assumed; the current project can be
          listed using gcloud config list --format='text(core.project)' and can
          be set using gcloud config set project PROJECTID.

          --project and its fallback core/project property play two roles in
          the invocation: they specify both the project of the resource to
          operate on, and the project for API enablement checks, quota, and
          billing. To specify a different project for quota and billing, use
          the --billing-project flag or the billing/quota_project property.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha logging sinks delete

        $ gcloud beta logging sinks delete
```

### gcloud logging sinks describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SINK_NAME_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud logging sinks describe - display information about a sink

SYNOPSIS
    gcloud logging sinks describe SINK_NAME
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Display information about a sink.

EXAMPLES
    To describe a sync 'my-bq-sync':

        $ gcloud logging sinks describe SINK_NAME_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     SINK_NAME
        The name of the sink to describe.

FLAGS
     At most one of these can be specified:

       --billing-account=BILLING_ACCOUNT_ID
          Billing account of the sink to describe.

       --folder=FOLDER_ID
          Folder of the sink to describe.

       --organization=ORGANIZATION_ID
          Organization of the sink to describe.

       --project=PROJECT_ID
          Project of the sink to describe.

          The Google Cloud project ID to use for this invocation. If omitted,
          then the current project is assumed; the current project can be
          listed using gcloud config list --format='text(core.project)' and can
          be set using gcloud config set project PROJECTID.

          --project and its fallback core/project property play two roles in
          the invocation: they specify both the project of the resource to
          operate on, and the project for API enablement checks, quota, and
          billing. To specify a different project for quota and billing, use
          the --billing-project flag or the billing/quota_project property.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha logging sinks describe

        $ gcloud beta logging sinks describe
```

### gcloud logging sinks list

```text
NAME
    gcloud logging sinks list - list the defined sinks

SYNOPSIS
    gcloud logging sinks list [--sink-filter=SINK_FILTER]
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [--filter=EXPRESSION] [--limit=LIMIT] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List the defined sinks.

EXAMPLES
    To list all defined sinks:

        $ gcloud logging sinks list --limit=10

FLAGS
     --sink-filter=SINK_FILTER
        A filter expression passed to the Logging API to constrain the sinks
        returned. For information on accepted values, see
        https://cloud.google.com/logging/docs/reference/v2/rpc/google.logging.v2#listsinksrequest

     At most one of these can be specified:

       --billing-account=BILLING_ACCOUNT_ID
          Billing account of the sinks to list.

       --folder=FOLDER_ID
          Folder of the sinks to list.

       --organization=ORGANIZATION_ID
          Organization of the sinks to list.

       --project=PROJECT_ID
          Project of the sinks to list.

          The Google Cloud project ID to use for this invocation. If omitted,
          then the current project is assumed; the current project can be
          listed using gcloud config list --format='text(core.project)' and can
          be set using gcloud config set project PROJECTID.

          --project and its fallback core/project property play two roles in
          the invocation: they specify both the project of the resource to
          operate on, and the project for API enablement checks, quota, and
          billing. To specify a different project for quota and billing, use
          the --billing-project flag or the billing/quota_project property.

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

NOTES
    These variants are also available:

        $ gcloud alpha logging sinks list

        $ gcloud beta logging sinks list
```

### gcloud logging sinks update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SINK_NAME_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud logging sinks update - update a sink

SYNOPSIS
    gcloud logging sinks update SINK_NAME [DESTINATION]
        [--add-exclusion=[description=DESCRIPTION],
          [disabled=DISABLED],[filter=FILTER],[name=NAME]] [--clear-exclusions]
        [--custom-writer-identity=SERVICE_ACCOUNT_EMAIL]
        [--description=DESCRIPTION] [--disabled] [--include-children]
        [--intercept-children] [--log-filter=LOG_FILTER]
        [--remove-exclusions=[EXCLUSION ID,...]]
        [--update-exclusion=[description=DESCRIPTION],
          [disabled=DISABLED],[filter=FILTER],[name=NAME]]
        [--use-partitioned-tables]
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Change the [DESTINATION] or --log-filter associated with a sink. The new
    destination must already exist and Cloud Logging must have permission to
    write to it.

    Log entries are exported to the new destination immediately.

EXAMPLES
    To only update a sink filter, run:

        $ gcloud logging sinks update SINK_NAME_ID --log-filter='severity>=ERROR' \
            --project=PROJECT_ID

    Detailed information about filters can be found at:
    https://cloud.google.com/logging/docs/view/logging-query-language

POSITIONAL ARGUMENTS
     SINK_NAME
        The name of the sink to update.

     [DESTINATION]
        A new destination for the sink. If omitted, the sink's existing
        destination is unchanged.

FLAGS
     --add-exclusion=[description=DESCRIPTION],[disabled=DISABLED],[filter=FILTER],[name=NAME]
        Add an exclusion filter for log entries that are not to be routed to
        the sink' destination. This flag can be repeated.

        The name and filter attributes are required. The following keys are
        accepted:

         name
            Required. An identifier, such as load-balancer-exclusion.
            Identifiers are limited to 100 characters and can include only
            letters, digits, underscores, hyphens, and periods.

         description
            Optional. A description of this exclusion.

         filter
            Required. Entries that match this advanced log filter will be
            excluded. Filter cannot be empty.

         disabled
            Optional. By default, an exclusion is not disabled. To disable an
            exclusion, include this key and specify any value.

     --clear-exclusions
        Remove all logging exclusions from the sink.

     --custom-writer-identity=SERVICE_ACCOUNT_EMAIL
        Writer identity for the sink. This flag can only be used if the
        destination is a log bucket in a different project. The writer identity
        is automatically generated when it is not provided for a sink.

     --description=DESCRIPTION
        Description of the sink.

     --disabled
        Disable the sink. Disabled sinks do not route logs to the sink
        destination. Specify --no-disabled to enable a disabled sink. If this
        flag is not specified, the value will not be updated.

     --include-children
        Whether to export log entries from all child projects and folders. Only
        applies to sinks for organizations and folders. To filter for a
        specific log across child resources, use the log_id function
        (https://cloud.google.com/logging/docs/view/logging-query-language#log_id).

     --intercept-children
        Whether to intercept log entries from all child projects and folders.
        Only applies to sinks for organizations and folders. To filter for a
        specific log across child resources, use the log_id function
        (https://cloud.google.com/logging/docs/view/logging-query-language#log_id).

     --log-filter=LOG_FILTER
        A new filter expression for the sink. If omitted, the sink's existing
        filter (if any) is unchanged.

     --remove-exclusions=[EXCLUSION ID,...]
        Specify the name of the Logging exclusion(s) to delete.

     --update-exclusion=[description=DESCRIPTION],[disabled=DISABLED],[filter=FILTER],[name=NAME]
        Update an exclusion filter for a log entry that is not to be exported.
        This flag can be repeated.

        The name attribute is required. The following keys are accepted:

         name
            Required. An identifier, such as load-balancer-exclusion.
            Identifiers are limited to 100 characters and can include only
            letters, digits, underscores, hyphens, and periods.

         description
            Optional. A description of this exclusion.

         filter
            Optional. Entries that match this advanced log filter will be
            excluded. Filter cannot be empty.

         disabled
            Optional. To disable an exclusion, include this key and specify any
            value. To enable a disabled exclusion, include this key, but do not
            specify any value. Do not include this key unless you want to
            change its value.

     Settings for sink exporting data to BigQuery.

     --use-partitioned-tables
        If specified, use BigQuery's partitioned tables. By default, Logging
        creates dated tables based on the log entries' timestamps, e.g.
        'syslog_20170523'. Partitioned tables remove the suffix and special
        query syntax
        (https://cloud.google.com/bigquery/docs/querying-partitioned-tables)
        must be used.

     At most one of these can be specified:

       --billing-account=BILLING_ACCOUNT_ID
          Billing account of the sink to update.

       --folder=FOLDER_ID
          Folder of the sink to update.

       --organization=ORGANIZATION_ID
          Organization of the sink to update.

       --project=PROJECT_ID
          Project of the sink to update.

          The Google Cloud project ID to use for this invocation. If omitted,
          then the current project is assumed; the current project can be
          listed using gcloud config list --format='text(core.project)' and can
          be set using gcloud config set project PROJECTID.

          --project and its fallback core/project property play two roles in
          the invocation: they specify both the project of the resource to
          operate on, and the project for API enablement checks, quota, and
          billing. To specify a different project for quota and billing, use
          the --billing-project flag or the billing/quota_project property.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha logging sinks update

        $ gcloud beta logging sinks update
```

### gcloud beta logging sinks create

```text
NAME
    gcloud beta logging sinks create - create a log sink

SYNOPSIS
    gcloud beta logging sinks create SINK_NAME DESTINATION
        [--custom-writer-identity=SERVICE_ACCOUNT_EMAIL]
        [--description=DESCRIPTION] [--disabled]
        [--exclusion=[description=DESCRIPTION],
          [disabled=DISABLED],[filter=FILTER],[name=NAME]] [--include-children]
        [--intercept-children] [--log-filter=LOG_FILTER]
        [--use-partitioned-tables]
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta logging sinks delete

```text
NAME
    gcloud beta logging sinks delete - delete a sink

SYNOPSIS
    gcloud beta logging sinks delete SINK_NAME
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta logging sinks describe

```text
NAME
    gcloud beta logging sinks describe - display information about a sink

SYNOPSIS
    gcloud beta logging sinks describe SINK_NAME
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta logging sinks list

```text
NAME
    gcloud beta logging sinks list - list the defined sinks

SYNOPSIS
    gcloud beta logging sinks list [--sink-filter=SINK_FILTER]
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [--filter=EXPRESSION] [--limit=LIMIT] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta logging sinks update

```text
NAME
    gcloud beta logging sinks update - update a sink

SYNOPSIS
    gcloud beta logging sinks update SINK_NAME [DESTINATION]
        [--add-exclusion=[description=DESCRIPTION],
          [disabled=DISABLED],[filter=FILTER],[name=NAME]] [--clear-exclusions]
        [--custom-writer-identity=SERVICE_ACCOUNT_EMAIL]
        [--description=DESCRIPTION] [--disabled] [--include-children]
        [--intercept-children] [--log-filter=LOG_FILTER]
        [--remove-exclusions=[EXCLUSION ID,...]]
        [--update-exclusion=[description=DESCRIPTION],
          [disabled=DISABLED],[filter=FILTER],[name=NAME]]
        [--use-partitioned-tables]
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha logging sinks create

```text
NAME
    gcloud alpha logging sinks create - create a log sink

SYNOPSIS
    gcloud alpha logging sinks create SINK_NAME DESTINATION
        [--custom-writer-identity=SERVICE_ACCOUNT_EMAIL]
        [--description=DESCRIPTION] [--disabled]
        [--exclusion=[description=DESCRIPTION],
          [disabled=DISABLED],[filter=FILTER],[name=NAME]] [--include-children]
        [--intercept-children] [--log-filter=LOG_FILTER]
        [--use-partitioned-tables]
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha logging sinks delete

```text
NAME
    gcloud alpha logging sinks delete - delete a sink

SYNOPSIS
    gcloud alpha logging sinks delete SINK_NAME
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha logging sinks describe

```text
NAME
    gcloud alpha logging sinks describe - display information about a sink

SYNOPSIS
    gcloud alpha logging sinks describe SINK_NAME
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha logging sinks list

```text
NAME
    gcloud alpha logging sinks list - list the defined sinks

SYNOPSIS
    gcloud alpha logging sinks list [--sink-filter=SINK_FILTER]
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [--filter=EXPRESSION] [--limit=LIMIT] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha logging sinks update

```text
NAME
    gcloud alpha logging sinks update - update a sink

SYNOPSIS
    gcloud alpha logging sinks update SINK_NAME [DESTINATION]
        [--add-exclusion=[description=DESCRIPTION],
          [disabled=DISABLED],[filter=FILTER],[name=NAME]] [--clear-exclusions]
        [--custom-writer-identity=SERVICE_ACCOUNT_EMAIL]
        [--description=DESCRIPTION] [--disabled] [--include-children]
        [--intercept-children] [--log-filter=LOG_FILTER]
        [--remove-exclusions=[EXCLUSION ID,...]]
        [--update-exclusion=[description=DESCRIPTION],
          [disabled=DISABLED],[filter=FILTER],[name=NAME]]
        [--use-partitioned-tables]
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud logging sinks create` | `SINK_NAME` | POSITIONAL ARGUMENTS | The name for the sink. |
| `gcloud logging sinks create` | `DESTINATION` | POSITIONAL ARGUMENTS | The destination for the sink. |
| `gcloud logging sinks create` | `--custom-writer-identity=SERVICE_ACCOUNT_EMAIL` | FLAGS | Writer identity for the sink. |
| `gcloud logging sinks create` | `--description=DESCRIPTION` | FLAGS | Description of the sink. |
| `gcloud logging sinks create` | `--disabled` | FLAGS | Sink will be disabled. |
| `gcloud logging sinks create` | `--exclusion=[description=DESCRIPTION],[disabled=DISABLED],[filter=FILTER],[name=NAME]` | FLAGS | Specify an exclusion filter for a log entry that is not to be exported. |
| `gcloud logging sinks create` | `--include-children` | FLAGS | Whether to export log entries from all child projects and folders. |
| `gcloud logging sinks create` | `--intercept-children` | FLAGS | Whether to intercept log entries from all child projects and folders. |
| `gcloud logging sinks create` | `--log-filter=LOG_FILTER` | FLAGS | A filter expression for the sink. |
| `gcloud logging sinks create` | `--use-partitioned-tables` | FLAGS | If specified, use BigQuery's partitioned tables. |
| `gcloud logging sinks create` | `--billing-account=BILLING_ACCOUNT_ID` | FLAGS | Billing account of the sink to create. |
| `gcloud logging sinks create` | `--folder=FOLDER_ID` | FLAGS | Folder of the sink to create. |
| `gcloud logging sinks create` | `--organization=ORGANIZATION_ID` | FLAGS | Organization of the sink to create. |
| `gcloud logging sinks create` | `--project=PROJECT_ID` | FLAGS | Project of the sink to create. |
| `gcloud logging sinks delete` | `SINK_NAME` | POSITIONAL ARGUMENTS | The name of the sink to delete. |
| `gcloud logging sinks delete` | `--billing-account=BILLING_ACCOUNT_ID` | FLAGS | Billing account of the sink to delete. |
| `gcloud logging sinks delete` | `--folder=FOLDER_ID` | FLAGS | Folder of the sink to delete. |
| `gcloud logging sinks delete` | `--organization=ORGANIZATION_ID` | FLAGS | Organization of the sink to delete. |
| `gcloud logging sinks delete` | `--project=PROJECT_ID` | FLAGS | Project of the sink to delete. |
| `gcloud logging sinks describe` | `SINK_NAME` | POSITIONAL ARGUMENTS | The name of the sink to describe. |
| `gcloud logging sinks describe` | `--billing-account=BILLING_ACCOUNT_ID` | FLAGS | Billing account of the sink to describe. |
| `gcloud logging sinks describe` | `--folder=FOLDER_ID` | FLAGS | Folder of the sink to describe. |
| `gcloud logging sinks describe` | `--organization=ORGANIZATION_ID` | FLAGS | Organization of the sink to describe. |
| `gcloud logging sinks describe` | `--project=PROJECT_ID` | FLAGS | Project of the sink to describe. |
| `gcloud logging sinks list` | `--sink-filter=SINK_FILTER` | FLAGS | A filter expression passed to the Logging API to constrain the sinks returned. |
| `gcloud logging sinks list` | `--billing-account=BILLING_ACCOUNT_ID` | FLAGS | Billing account of the sinks to list. |
| `gcloud logging sinks list` | `--folder=FOLDER_ID` | FLAGS | Folder of the sinks to list. |
| `gcloud logging sinks list` | `--organization=ORGANIZATION_ID` | FLAGS | Organization of the sinks to list. |
| `gcloud logging sinks list` | `--project=PROJECT_ID` | FLAGS | Project of the sinks to list. |
| `gcloud logging sinks list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud logging sinks list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud logging sinks list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud logging sinks update` | `SINK_NAME` | POSITIONAL ARGUMENTS | The name of the sink to update. |
| `gcloud logging sinks update` | `[DESTINATION]` | POSITIONAL ARGUMENTS | A new destination for the sink. (When it is omitted, the help says: "If omitted, the sink's existing destination is unchanged.") |
| `gcloud logging sinks update` | `--add-exclusion=[description=DESCRIPTION],[disabled=DISABLED],[filter=FILTER],[name=NAME]` | FLAGS | Add an exclusion filter for log entries that are not to be routed to the sink' destination. |
| `gcloud logging sinks update` | `--clear-exclusions` | FLAGS | Remove all logging exclusions from the sink. |
| `gcloud logging sinks update` | `--custom-writer-identity=SERVICE_ACCOUNT_EMAIL` | FLAGS | Writer identity for the sink. |
| `gcloud logging sinks update` | `--description=DESCRIPTION` | FLAGS | Description of the sink. |
| `gcloud logging sinks update` | `--disabled` | FLAGS | Disable the sink. |
| `gcloud logging sinks update` | `--include-children` | FLAGS | Whether to export log entries from all child projects and folders. |
| `gcloud logging sinks update` | `--intercept-children` | FLAGS | Whether to intercept log entries from all child projects and folders. |
| `gcloud logging sinks update` | `--log-filter=LOG_FILTER` | FLAGS | A new filter expression for the sink. |
| `gcloud logging sinks update` | `--remove-exclusions=[EXCLUSION ID,...]` | FLAGS | Specify the name of the Logging exclusion(s) to delete. |
| `gcloud logging sinks update` | `--update-exclusion=[description=DESCRIPTION],[disabled=DISABLED],[filter=FILTER],[name=NAME]` | FLAGS | Update an exclusion filter for a log entry that is not to be exported. |
| `gcloud logging sinks update` | `--use-partitioned-tables` | FLAGS | If specified, use BigQuery's partitioned tables. |
| `gcloud logging sinks update` | `--billing-account=BILLING_ACCOUNT_ID` | FLAGS | Billing account of the sink to update. |
| `gcloud logging sinks update` | `--folder=FOLDER_ID` | FLAGS | Folder of the sink to update. |
| `gcloud logging sinks update` | `--organization=ORGANIZATION_ID` | FLAGS | Organization of the sink to update. |
| `gcloud logging sinks update` | `--project=PROJECT_ID` | FLAGS | Project of the sink to update. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`BUCKET_ID`, `SINK_NAME_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/logging/sinks (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
