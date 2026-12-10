---
source: https://docs.cloud.google.com/sdk/gcloud/reference/logging/buckets
---

# gcloud logging buckets

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud logging buckets create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud logging buckets create - create a bucket

SYNOPSIS
    gcloud logging buckets create BUCKET_ID --location=LOCATION [--async]
        [--cmek-kms-key-name=CMEK_KMS_KEY_NAME] [--description=DESCRIPTION]
        [--enable-analytics] [--index=[KEY=VALUE, ...,...]]
        [--restricted-fields=[RESTRICTED_FIELD,...]]
        [--retention-days=RETENTION_DAYS] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    After creating a bucket, use a log sink to route logs into the bucket.

EXAMPLES
    To create a bucket 'my-bucket' in location 'global', run:

        $ gcloud logging buckets create my-bucket --location=global \
            --description="my custom bucket" \
            --project=PROJECT_ID

    To create a bucket with extended retention, run:

        $ gcloud logging buckets create my-bucket --location=global \
            --retention-days=365 \
            --project=PROJECT_ID

    To create a bucket in cloud region 'us-central1', run:

        $ gcloud logging buckets create my-bucket --location=us-central1 \
            --project=PROJECT_ID

    To create a bucket with custom index of 'jsonPayload.foo', run:

        $ gcloud logging buckets create my-bucket \
            --index=fieldPath=jsonPayload.foo,type=INDEX_TYPE_STRING \
            --project=PROJECT_ID

    To create a bucket with custom CMEK, run:

        $ gcloud logging buckets create my-bucket --location=us-central1 \
            --cmek-kms-key-name=CMEK_KMS_KEY_NAME \
            --project=PROJECT_ID

    To asynchronously create a bucket enrolled into Log Analytics, run:

        $ gcloud logging buckets create my-bucket --location=global \
            --async --enable-analytics \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     BUCKET_ID
        ID of the bucket to create.

REQUIRED FLAGS
     --location=LOCATION
        Location in which to create the bucket. Once the bucket is created, the
        location cannot be changed.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --cmek-kms-key-name=CMEK_KMS_KEY_NAME
        A valid kms_key_name will enable CMEK for the bucket.

     --description=DESCRIPTION
        A textual description for the bucket.

     --enable-analytics
        Whether to opt the bucket into Log Analytics. Once opted in, the bucket
        cannot be opted out of Log Analytics.

     --index=[KEY=VALUE, ...,...]
        Specify an index to be added to the log bucket. This flag can be
        repeated. The fieldPath and type attributes are required. For example:
        --index=fieldPath=jsonPayload.foo,type=INDEX_TYPE_STRING. The following
        keys are accepted:

         fieldPath
            The LogEntry field path to index. For example:
            jsonPayload.request.status. Paths are limited to 800 characters and
            can include only letters, digits, underscores, hyphens, and
            periods.

         type
            The type of data in this index. For example: INDEX_TYPE_STRING
            Supported types are INDEX_TYPE_STRING and INDEX_TYPE_INTEGER.

     --restricted-fields=[RESTRICTED_FIELD,...]
        Comma-separated list of field paths that require permission checks in
        this bucket. The following fields and their children are eligible:
        textPayload, jsonPayload, protoPayload, httpRequest, labels,
        sourceLocation.

     --retention-days=RETENTION_DAYS
        The period logs will be retained, after which logs will automatically
        be deleted. The default is 30 days.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha logging buckets create

        $ gcloud beta logging buckets create
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud logging buckets create my-bucket \
    --index=fieldPath=jsonPayload.foo,type=INDEX_TYPE_STRING \
    --location=global \
    --project=PROJECT_ID
```

### gcloud logging buckets delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`BUCKET_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud logging buckets delete - delete a bucket

SYNOPSIS
    gcloud logging buckets delete BUCKET_ID --location=LOCATION
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete bucket 'BUCKET_ID' in location 'global', run:

        $ gcloud logging buckets delete BUCKET_ID --location=global \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     BUCKET_ID
        ID of the bucket to delete.

REQUIRED FLAGS
     --location=LOCATION
        Location of the bucket.

OPTIONAL FLAGS
     At most one of these can be specified:

       --billing-account=BILLING_ACCOUNT_ID
          Billing account of the bucket to delete.

       --folder=FOLDER_ID
          Folder of the bucket to delete.

       --organization=ORGANIZATION_ID
          Organization of the bucket to delete.

       --project=PROJECT_ID
          Project of the bucket to delete.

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

        $ gcloud alpha logging buckets delete

        $ gcloud beta logging buckets delete
```

### gcloud logging buckets describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`BUCKET_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud logging buckets describe - display information about a bucket

SYNOPSIS
    gcloud logging buckets describe BUCKET_ID --location=LOCATION
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Display information about a bucket.

EXAMPLES
    To describe a bucket in a project, run:

        $ gcloud logging buckets describe BUCKET_ID --location=global \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     BUCKET_ID
        The id of the bucket to describe.

REQUIRED FLAGS
     --location=LOCATION
        Location of the bucket.

OPTIONAL FLAGS
     At most one of these can be specified:

       --billing-account=BILLING_ACCOUNT_ID
          Billing account of the bucket to describe.

       --folder=FOLDER_ID
          Folder of the bucket to describe.

       --organization=ORGANIZATION_ID
          Organization of the bucket to describe.

       --project=PROJECT_ID
          Project of the bucket to describe.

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

        $ gcloud alpha logging buckets describe

        $ gcloud beta logging buckets describe
```

### gcloud logging buckets list

```text
NAME
    gcloud logging buckets list - list the defined buckets

SYNOPSIS
    gcloud logging buckets list [--location=LOCATION]
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List the buckets for a project.

EXAMPLES
    To list the buckets in a project, run:

        $ gcloud logging buckets list

FLAGS
     --location=LOCATION
        Location from which to list buckets. By default, buckets in all
        locations will be listed

     At most one of these can be specified:

       --billing-account=BILLING_ACCOUNT_ID
          Billing account of the buckets to list.

       --folder=FOLDER_ID
          Folder of the buckets to list.

       --organization=ORGANIZATION_ID
          Organization of the buckets to list.

       --project=PROJECT_ID
          Project of the buckets to list.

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

        $ gcloud alpha logging buckets list

        $ gcloud beta logging buckets list
```

### gcloud logging buckets undelete

Adapted (not in the official docs): in this help text, the `undelete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`BUCKET_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud logging buckets undelete - undelete a bucket

SYNOPSIS
    gcloud logging buckets undelete BUCKET_ID --location=LOCATION
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To undelete bucket 'BUCKET_ID' in location 'global', run:

        $ gcloud logging buckets undelete BUCKET_ID --location=global \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     BUCKET_ID
        ID of the bucket to undelete.

REQUIRED FLAGS
     --location=LOCATION
        Location of the bucket.

OPTIONAL FLAGS
     At most one of these can be specified:

       --billing-account=BILLING_ACCOUNT_ID
          Billing account of the bucket to undelete.

       --folder=FOLDER_ID
          Folder of the bucket to undelete.

       --organization=ORGANIZATION_ID
          Organization of the bucket to undelete.

       --project=PROJECT_ID
          Project of the bucket to undelete.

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

        $ gcloud alpha logging buckets undelete

        $ gcloud beta logging buckets undelete
```

### gcloud logging buckets update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`BUCKET_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud logging buckets update - update a bucket

SYNOPSIS
    gcloud logging buckets update BUCKET_ID --location=LOCATION
        [--add-index=[KEY=VALUE, ...,...]] [--async] [--clear-indexes]
        [--cmek-kms-key-name=CMEK_KMS_KEY_NAME] [--description=DESCRIPTION]
        [--enable-analytics] [--locked] [--remove-indexes=[FIELD PATH,...]]
        [--restricted-fields=[RESTRICTED_FIELD,...]]
        [--retention-days=RETENTION_DAYS] [--update-index=[KEY=VALUE, ...,...]]
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update the properties of a bucket.

EXAMPLES
    To update a bucket in your project, run:

        $ gcloud logging buckets update BUCKET_ID --location=global \
           --description=my-new-description \
           --project=PROJECT_ID

    To update a bucket in your project and remove all indexes, run:

        $ gcloud logging buckets update BUCKET_ID --location=global \
           --clear-indexes \
           --project=PROJECT_ID

    To update a bucket in your project and remove an index, run:

        $ gcloud logging buckets update BUCKET_ID --location=global \
           --remove-indexes=jsonPayload.foo2 \
           --project=PROJECT_ID

    To update a bucket in your project and add an index, run:

        $ gcloud logging buckets update BUCKET_ID --location=global \
           --add-index=fieldPath=jsonPayload.foo2,type=INDEX_TYPE_STRING \
           --project=PROJECT_ID

    To update a bucket in your project and update an existing index, run:

        $ gcloud logging buckets update BUCKET_ID --location=global \
           --update-index=fieldPath=jsonPayload.foo,type=INDEX_TYPE_INTEGER \
           --project=PROJECT_ID

    To update a bucket in your project and update existing cmek, run:

        $ gcloud logging buckets update BUCKET_ID --location=global \
           --cmek-kms-key-name=CMEK_KEY_NAME \
           --project=PROJECT_ID

    To asynchronously enroll a bucket in your project into Log Analytics, run:

        $ gcloud logging buckets update BUCKET_ID --location=global \
           --async --enable-analytics \
           --project=PROJECT_ID

POSITIONAL ARGUMENTS
     BUCKET_ID
        The id of the bucket to update.

REQUIRED FLAGS
     --location=LOCATION
        Location of the bucket.

OPTIONAL FLAGS
     --add-index=[KEY=VALUE, ...,...]
        Add an index to be added to the log bucket. This flag can be repeated.
        The fieldPath and type attributes are required. For example:
        --index=fieldPath=jsonPayload.foo,type=INDEX_TYPE_STRING. The following
        keys are accepted:

         fieldPath
            The LogEntry field path to index. For example:
            jsonPayload.request.status. Paths are limited to 800 characters and
            can include only letters, digits, underscores, hyphens, and
            periods.

         type
            The type of data in this index. For example: INDEX_TYPE_STRING
            Supported types are strings and integers.

     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --clear-indexes
        Remove all logging indexes from the bucket.

     --cmek-kms-key-name=CMEK_KMS_KEY_NAME
        A valid kms_key_name will enable CMEK for the bucket.

     --description=DESCRIPTION
        A new description for the bucket.

     --enable-analytics
        Whether to opt the bucket into Log Analytics. Once opted in, the bucket
        cannot be opted out of Log Analytics.

     --locked
        Lock the bucket and prevent it from being modified or deleted (unless
        it is empty).

     --remove-indexes=[FIELD PATH,...]
        Specify the field path of the logging index(es) to delete.

     --restricted-fields=[RESTRICTED_FIELD,...]
        A new set of restricted fields for the bucket.

     --retention-days=RETENTION_DAYS
        A new retention period for the bucket.

     --update-index=[KEY=VALUE, ...,...]
        Update an index to be added to the log bucket. This will update the
        type of the index, and also update its createTime to the new update
        time. This flag can be repeated. The fieldPath and type attributes are
        required. For example:
        --index=fieldPath=jsonPayload.foo,type=INDEX_TYPE_STRING. The following
        keys are accepted:

         fieldPath
            The LogEntry field path to index. For example:
            jsonPayload.request.status. Paths are limited to 800 characters and
            can include only letters, digits, underscores, hyphens, and
            periods.

         type
            The type of data in this index. For example: INDEX_TYPE_STRING
            Supported types are strings and integers.

     At most one of these can be specified:

       --billing-account=BILLING_ACCOUNT_ID
          Billing account of the bucket to update.

       --folder=FOLDER_ID
          Folder of the bucket to update.

       --organization=ORGANIZATION_ID
          Organization of the bucket to update.

       --project=PROJECT_ID
          Project of the bucket to update.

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

        $ gcloud alpha logging buckets update

        $ gcloud beta logging buckets update
```

### gcloud beta logging buckets create

```text
NAME
    gcloud beta logging buckets create - create a bucket

SYNOPSIS
    gcloud beta logging buckets create BUCKET_ID --location=LOCATION [--async]
        [--cmek-kms-key-name=CMEK_KMS_KEY_NAME] [--description=DESCRIPTION]
        [--enable-analytics] [--index=[KEY=VALUE, ...,...]]
        [--restricted-fields=[RESTRICTED_FIELD,...]]
        [--retention-days=RETENTION_DAYS] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta logging buckets delete

```text
NAME
    gcloud beta logging buckets delete - delete a bucket

SYNOPSIS
    gcloud beta logging buckets delete BUCKET_ID --location=LOCATION
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta logging buckets describe

```text
NAME
    gcloud beta logging buckets describe - display information about a bucket

SYNOPSIS
    gcloud beta logging buckets describe BUCKET_ID --location=LOCATION
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta logging buckets list

```text
NAME
    gcloud beta logging buckets list - list the defined buckets

SYNOPSIS
    gcloud beta logging buckets list [--location=LOCATION]
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta logging buckets undelete

```text
NAME
    gcloud beta logging buckets undelete - undelete a bucket

SYNOPSIS
    gcloud beta logging buckets undelete BUCKET_ID --location=LOCATION
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta logging buckets update

```text
NAME
    gcloud beta logging buckets update - update a bucket

SYNOPSIS
    gcloud beta logging buckets update BUCKET_ID --location=LOCATION
        [--add-index=[KEY=VALUE, ...,...]] [--async] [--clear-indexes]
        [--cmek-kms-key-name=CMEK_KMS_KEY_NAME] [--description=DESCRIPTION]
        [--enable-analytics] [--locked] [--remove-indexes=[FIELD PATH,...]]
        [--restricted-fields=[RESTRICTED_FIELD,...]]
        [--retention-days=RETENTION_DAYS] [--update-index=[KEY=VALUE, ...,...]]
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha logging buckets create

```text
NAME
    gcloud alpha logging buckets create - create a bucket

SYNOPSIS
    gcloud alpha logging buckets create BUCKET_ID --location=LOCATION [--async]
        [--cmek-kms-key-name=CMEK_KMS_KEY_NAME] [--description=DESCRIPTION]
        [--enable-analytics] [--index=[KEY=VALUE, ...,...]]
        [--restricted-fields=[RESTRICTED_FIELD,...]]
        [--retention-days=RETENTION_DAYS] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha logging buckets delete

```text
NAME
    gcloud alpha logging buckets delete - delete a bucket

SYNOPSIS
    gcloud alpha logging buckets delete BUCKET_ID --location=LOCATION
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha logging buckets describe

```text
NAME
    gcloud alpha logging buckets describe - display information about a bucket

SYNOPSIS
    gcloud alpha logging buckets describe BUCKET_ID --location=LOCATION
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha logging buckets list

```text
NAME
    gcloud alpha logging buckets list - list the defined buckets

SYNOPSIS
    gcloud alpha logging buckets list [--location=LOCATION]
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha logging buckets undelete

```text
NAME
    gcloud alpha logging buckets undelete - undelete a bucket

SYNOPSIS
    gcloud alpha logging buckets undelete BUCKET_ID --location=LOCATION
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha logging buckets update

```text
NAME
    gcloud alpha logging buckets update - update a bucket

SYNOPSIS
    gcloud alpha logging buckets update BUCKET_ID --location=LOCATION
        [--add-index=[KEY=VALUE, ...,...]] [--async] [--clear-indexes]
        [--cmek-kms-key-name=CMEK_KMS_KEY_NAME] [--description=DESCRIPTION]
        [--enable-analytics] [--locked] [--remove-indexes=[FIELD PATH,...]]
        [--restricted-fields=[RESTRICTED_FIELD,...]]
        [--retention-days=RETENTION_DAYS] [--update-index=[KEY=VALUE, ...,...]]
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud logging buckets create` | `BUCKET_ID` | POSITIONAL ARGUMENTS | ID of the bucket to create. |
| `gcloud logging buckets create` | `--location=LOCATION` | REQUIRED FLAGS | Location in which to create the bucket. |
| `gcloud logging buckets create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud logging buckets create` | `--cmek-kms-key-name=CMEK_KMS_KEY_NAME` | OPTIONAL FLAGS | A valid kms\_key\_name will enable CMEK for the bucket. |
| `gcloud logging buckets create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | A textual description for the bucket. |
| `gcloud logging buckets create` | `--enable-analytics` | OPTIONAL FLAGS | Whether to opt the bucket into Log Analytics. |
| `gcloud logging buckets create` | `--index=[KEY=VALUE, ...,...]` | OPTIONAL FLAGS | Specify an index to be added to the log bucket. |
| `gcloud logging buckets create` | `--restricted-fields=[RESTRICTED_FIELD,...]` | OPTIONAL FLAGS | Comma-separated list of field paths that require permission checks in this bucket. |
| `gcloud logging buckets create` | `--retention-days=RETENTION_DAYS` | OPTIONAL FLAGS | The period logs will be retained, after which logs will automatically be deleted. |
| `gcloud logging buckets delete` | `BUCKET_ID` | POSITIONAL ARGUMENTS | ID of the bucket to delete. |
| `gcloud logging buckets delete` | `--location=LOCATION` | REQUIRED FLAGS | Location of the bucket. |
| `gcloud logging buckets delete` | `--billing-account=BILLING_ACCOUNT_ID` | OPTIONAL FLAGS | Billing account of the bucket to delete. |
| `gcloud logging buckets delete` | `--folder=FOLDER_ID` | OPTIONAL FLAGS | Folder of the bucket to delete. |
| `gcloud logging buckets delete` | `--organization=ORGANIZATION_ID` | OPTIONAL FLAGS | Organization of the bucket to delete. |
| `gcloud logging buckets delete` | `--project=PROJECT_ID` | OPTIONAL FLAGS | Project of the bucket to delete. |
| `gcloud logging buckets describe` | `BUCKET_ID` | POSITIONAL ARGUMENTS | The id of the bucket to describe. |
| `gcloud logging buckets describe` | `--location=LOCATION` | REQUIRED FLAGS | Location of the bucket. |
| `gcloud logging buckets describe` | `--billing-account=BILLING_ACCOUNT_ID` | OPTIONAL FLAGS | Billing account of the bucket to describe. |
| `gcloud logging buckets describe` | `--folder=FOLDER_ID` | OPTIONAL FLAGS | Folder of the bucket to describe. |
| `gcloud logging buckets describe` | `--organization=ORGANIZATION_ID` | OPTIONAL FLAGS | Organization of the bucket to describe. |
| `gcloud logging buckets describe` | `--project=PROJECT_ID` | OPTIONAL FLAGS | Project of the bucket to describe. |
| `gcloud logging buckets list` | `--location=LOCATION` | FLAGS | Location from which to list buckets. |
| `gcloud logging buckets list` | `--billing-account=BILLING_ACCOUNT_ID` | FLAGS | Billing account of the buckets to list. |
| `gcloud logging buckets list` | `--folder=FOLDER_ID` | FLAGS | Folder of the buckets to list. |
| `gcloud logging buckets list` | `--organization=ORGANIZATION_ID` | FLAGS | Organization of the buckets to list. |
| `gcloud logging buckets list` | `--project=PROJECT_ID` | FLAGS | Project of the buckets to list. |
| `gcloud logging buckets list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud logging buckets list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud logging buckets list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud logging buckets list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud logging buckets list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud logging buckets undelete` | `BUCKET_ID` | POSITIONAL ARGUMENTS | ID of the bucket to undelete. |
| `gcloud logging buckets undelete` | `--location=LOCATION` | REQUIRED FLAGS | Location of the bucket. |
| `gcloud logging buckets undelete` | `--billing-account=BILLING_ACCOUNT_ID` | OPTIONAL FLAGS | Billing account of the bucket to undelete. |
| `gcloud logging buckets undelete` | `--folder=FOLDER_ID` | OPTIONAL FLAGS | Folder of the bucket to undelete. |
| `gcloud logging buckets undelete` | `--organization=ORGANIZATION_ID` | OPTIONAL FLAGS | Organization of the bucket to undelete. |
| `gcloud logging buckets undelete` | `--project=PROJECT_ID` | OPTIONAL FLAGS | Project of the bucket to undelete. |
| `gcloud logging buckets update` | `BUCKET_ID` | POSITIONAL ARGUMENTS | The id of the bucket to update. |
| `gcloud logging buckets update` | `--location=LOCATION` | REQUIRED FLAGS | Location of the bucket. |
| `gcloud logging buckets update` | `--add-index=[KEY=VALUE, ...,...]` | OPTIONAL FLAGS | Add an index to be added to the log bucket. |
| `gcloud logging buckets update` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud logging buckets update` | `--clear-indexes` | OPTIONAL FLAGS | Remove all logging indexes from the bucket. |
| `gcloud logging buckets update` | `--cmek-kms-key-name=CMEK_KMS_KEY_NAME` | OPTIONAL FLAGS | A valid kms\_key\_name will enable CMEK for the bucket. |
| `gcloud logging buckets update` | `--description=DESCRIPTION` | OPTIONAL FLAGS | A new description for the bucket. |
| `gcloud logging buckets update` | `--enable-analytics` | OPTIONAL FLAGS | Whether to opt the bucket into Log Analytics. |
| `gcloud logging buckets update` | `--locked` | OPTIONAL FLAGS | Lock the bucket and prevent it from being modified or deleted (unless it is empty). |
| `gcloud logging buckets update` | `--remove-indexes=[FIELD PATH,...]` | OPTIONAL FLAGS | Specify the field path of the logging index(es) to delete. |
| `gcloud logging buckets update` | `--restricted-fields=[RESTRICTED_FIELD,...]` | OPTIONAL FLAGS | A new set of restricted fields for the bucket. |
| `gcloud logging buckets update` | `--retention-days=RETENTION_DAYS` | OPTIONAL FLAGS | A new retention period for the bucket. |
| `gcloud logging buckets update` | `--update-index=[KEY=VALUE, ...,...]` | OPTIONAL FLAGS | Update an index to be added to the log bucket. |
| `gcloud logging buckets update` | `--billing-account=BILLING_ACCOUNT_ID` | OPTIONAL FLAGS | Billing account of the bucket to update. |
| `gcloud logging buckets update` | `--folder=FOLDER_ID` | OPTIONAL FLAGS | Folder of the bucket to update. |
| `gcloud logging buckets update` | `--organization=ORGANIZATION_ID` | OPTIONAL FLAGS | Organization of the bucket to update. |
| `gcloud logging buckets update` | `--project=PROJECT_ID` | OPTIONAL FLAGS | Project of the bucket to update. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `undelete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`BUCKET_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `--index` example omits `--location`, which the SYNOPSIS requires (`gcloud logging buckets create BUCKET_ID --location=LOCATION`; gcloud 593.0.0: "argument --location: Must be specified"); the runnable form adds `--location=global`, the location of the other examples on this page.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/logging/buckets (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
