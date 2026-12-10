---
source: https://docs.cloud.google.com/sdk/gcloud/reference/metastore/services/backups
---

# gcloud metastore services backups

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud metastore services backups add-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains, name the existing resources with placeholders (`BACKUP_ID`), also in their descriptions and add `--location=LOCATION`, `--service=SERVICE`, which the SYNOPSIS requires with the short ID (Notes); the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud metastore services backups add-iam-policy-binding - add an IAM
        policy binding to a backup

SYNOPSIS
    gcloud metastore services backups add-iam-policy-binding
        (BACKUP : --location=LOCATION --service=SERVICE) --member=PRINCIPAL
        --role=ROLE [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Add an IAM policy binding to a backup.

EXAMPLES
    To add an IAM policy binding for the role of 'roles/metastore.admin' for
    the user 'PRINCIPAL_EMAIL', run:

        $ gcloud metastore services backups add-iam-policy-binding \
            BACKUP_ID --member='user:PRINCIPAL_EMAIL' \
            --role='roles/metastore.admin' \
            --project=PROJECT_ID \
            --location=LOCATION \
            --service=SERVICE

    See https://cloud.google.com/dataproc-metastore/docs/iam-and-access-control
    for details of policy role and member types.

POSITIONAL ARGUMENTS
     Backup resource - Backup for which to add the IAM policy to. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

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

       --location=LOCATION
          The location of the Dataproc Metastore service.

          If not specified, will use default metastore/location.

          To set the location attribute:
          + provide the argument backup on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property metastore/location.

       --service=SERVICE
          The identifier of the Dataproc Metastore service

          To set the service attribute:
          + provide the argument backup on the command line with a fully
            specified name;
          + provide the argument --service on the command line.

REQUIRED FLAGS
     --member=PRINCIPAL
        The principal to add the binding for. Should be of the form
        user|group|serviceAccount:email or domain:domain.

        Examples: user:test-user@example.com, group:admins@example.com,
        serviceAccount:SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com, or
        domain:example.com.

        Some resources also accept the following special values:
        * allUsers - Special identifier that represents anyone who is on the
          internet, with or without a Google account.
        * allAuthenticatedUsers - Special identifier that represents anyone
          who is authenticated with a Google account or a service account.

     --role=ROLE
        Role name to assign to the principal. The role name is the complete
        path of a predefined role, such as roles/logging.viewer, or the role ID
        for a custom role, such as
        organizations/{ORGANIZATION_ID}/roles/logging.viewer.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the metastore/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/dataproc-metastore/docs

NOTES
    These variants are also available:

        $ gcloud alpha metastore services backups add-iam-policy-binding

        $ gcloud beta metastore services backups add-iam-policy-binding
```

### gcloud metastore services backups create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SERVICE_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud metastore services backups create - backup a service

SYNOPSIS
    gcloud metastore services backups create
        (BACKUP : --location=LOCATION --service=SERVICE) [--async]
        [--description=DESCRIPTION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Backup metadata and the resource configuration of a service.

EXAMPLES
    To make a backup named my-backup and description test description of the
    service SERVICE_ID, run:

        $ gcloud metastore services backups create my-backup \
          --service=SERVICE_ID --description='test description' \
          --project=PROJECT_ID \
          --location=LOCATION

POSITIONAL ARGUMENTS
     Backup resource - Arguments and flags that specify the backup you want to
     create. The arguments in this group can be used to specify the attributes
     of this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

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

       --location=LOCATION
          The location of the Dataproc Metastore service.

          If not specified, will use default metastore/location.

          To set the location attribute:
          + provide the argument backup on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property metastore/location.

       --service=SERVICE
          The identifier of the Dataproc Metastore service

          To set the service attribute:
          + provide the argument backup on the command line with a fully
            specified name;
          + provide the argument --service on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        The description of this backup.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the metastore/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/dataproc-metastore/docs

NOTES
    These variants are also available:

        $ gcloud alpha metastore services backups create

        $ gcloud beta metastore services backups create
```

### gcloud metastore services backups delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`BACKUP_ID`, `SERVICE_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud metastore services backups delete - delete a service backup

SYNOPSIS
    gcloud metastore services backups delete
        (BACKUP : --location=LOCATION --service=SERVICE) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a backup.

    If run asynchronously with --async, exits after printing an operation name
    that can be used to poll the status of the deletion via:

        gcloud metastore operations describe

EXAMPLES
    To delete a backup named BACKUP_ID from the service SERVICE_ID, run:

        $ gcloud metastore services backups delete BACKUP_ID \
          --service=SERVICE_ID \
          --project=PROJECT_ID \
          --location=LOCATION

POSITIONAL ARGUMENTS
     Backup resource - Backup to delete. The arguments in this group can be
     used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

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

       --location=LOCATION
          The location of the Dataproc Metastore service.

          If not specified, will use default metastore/location.

          To set the location attribute:
          + provide the argument backup on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property metastore/location.

       --service=SERVICE
          The identifier of the Dataproc Metastore service

          To set the service attribute:
          + provide the argument backup on the command line with a fully
            specified name;
          + provide the argument --service on the command line.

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
    This command uses the metastore/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/dataproc-metastore/docs

NOTES
    These variants are also available:

        $ gcloud alpha metastore services backups delete

        $ gcloud beta metastore services backups delete
```

### gcloud metastore services backups describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`BACKUP_ID`, `SERVICE_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires with the short ID, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud metastore services backups describe - describe a backup

SYNOPSIS
    gcloud metastore services backups describe
        (BACKUP : --location=LOCATION --service=SERVICE) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a backup.

    Displays all details of a backup given a valid backup ID.

EXAMPLES
    To describe a backup with the ID BACKUP_ID under service SERVICE_ID, run:

        $ gcloud metastore services backups describe BACKUP_ID \
            --service=SERVICE_ID \
            --project=PROJECT_ID \
            --location=LOCATION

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

       --location=LOCATION
          The location of the Dataproc Metastore service.

          If not specified, will use default metastore/location.

          To set the location attribute:
          + provide the argument backup on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property metastore/location.

       --service=SERVICE
          The identifier of the Dataproc Metastore service

          To set the service attribute:
          + provide the argument backup on the command line with a fully
            specified name;
          + provide the argument --service on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the metastore/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/dataproc-metastore/docs

NOTES
    These variants are also available:

        $ gcloud alpha metastore services backups describe

        $ gcloud beta metastore services backups describe
```

### gcloud metastore services backups get-iam-policy

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`) and add `--location=LOCATION`, `--service=SERVICE`, which the SYNOPSIS requires with the short ID (Notes); the `get-iam-policy` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`BACKUP_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

Caution (not in the official docs): the DESCRIPTION below says that the "etag" field "should be removed to be used as set-iam-policy input", while the same paragraph says that the etag allows "detection of concurrent policy updates". A policy file without the etag is not checked against the version you read, so a change that someone else made after your `get-iam-policy` can be overwritten; keep the etag in the file (see Notes).

```text
NAME
    gcloud metastore services backups get-iam-policy - get the IAM policy for
        the backup

SYNOPSIS
    gcloud metastore services backups get-iam-policy
        (BACKUP : --location=LOCATION --service=SERVICE) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud metastore services backups get-iam-policy displays the IAM policy
    associated with the backup. If formatted as JSON, the output can be edited
    and used as a policy file for set-iam-policy. The output includes an "etag"
    field identifying the version emitted and allowing detection of concurrent
    policy updates. The "etag" field should be removed to be used as
    set-iam-policy input; see gcloud metastore services backups set-iam-policy
    for additional details.

EXAMPLES
    To print the IAM policy for a given backup, run:

        $ gcloud metastore services backups get-iam-policy BACKUP_ID \
            --project=PROJECT_ID \
            --location=LOCATION \
            --service=SERVICE

POSITIONAL ARGUMENTS
     Backup resource - Backup for which to display the IAM policy. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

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

       --location=LOCATION
          The location of the Dataproc Metastore service.

          If not specified, will use default metastore/location.

          To set the location attribute:
          + provide the argument backup on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property metastore/location.

       --service=SERVICE
          The identifier of the Dataproc Metastore service

          To set the service attribute:
          + provide the argument backup on the command line with a fully
            specified name;
          + provide the argument --service on the command line.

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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the metastore/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/dataproc-metastore/docs

NOTES
    These variants are also available:

        $ gcloud alpha metastore services backups get-iam-policy

        $ gcloud beta metastore services backups get-iam-policy
```

### gcloud metastore services backups list

Adapted (not in the official docs): in this help text, the `list` example adds `--location=LOCATION`, which the SYNOPSIS requires with the short ID (the project is left as the help gives it) (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud metastore services backups list - list backups under a Dataproc
        Metastore service

SYNOPSIS
    gcloud metastore services backups list
        (--service=SERVICE : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Lists all backups under the specified Dataproc Metastore service.

EXAMPLES
    To list all backups under service my-service, run:

        $ gcloud metastore services backups list --service=my-service \
            --location=LOCATION

    To list all backups under all services and all locations, run:

        $ gcloud metastore services backups list --service=- --location=-

REQUIRED FLAGS
     Service resource - The service to list the backups for. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument --service on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --service=SERVICE
          ID of the service or fully qualified identifier for the service.

          To set the service attribute:
          + provide the argument --service on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          The location of the Dataproc Metastore service.

          If not specified, will use default metastore/location.

          To set the location attribute:
          + provide the argument --service on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property metastore/location.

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
    This command uses the metastore/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/dataproc-metastore/docs

NOTES
    These variants are also available:

        $ gcloud alpha metastore services backups list

        $ gcloud beta metastore services backups list
```

### gcloud metastore services backups remove-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains, name the existing resources with placeholders (`BACKUP_ID`), also in their descriptions and add `--location=LOCATION`, `--service=SERVICE`, which the SYNOPSIS requires with the short ID (Notes); the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud metastore services backups remove-iam-policy-binding - remove an IAM
        policy binding from a backup

SYNOPSIS
    gcloud metastore services backups remove-iam-policy-binding
        (BACKUP : --location=LOCATION --service=SERVICE) --member=PRINCIPAL
        --role=ROLE [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Remove an IAM policy binding from a backup.

EXAMPLES
    To remove an IAM policy binding for the role of 'roles/metastore.admin' for
    the user 'PRINCIPAL_EMAIL', run:

        $ gcloud metastore services backups remove-iam-policy-binding \
            BACKUP_ID --member='user:PRINCIPAL_EMAIL' \
            --role='roles/metastore.admin' \
            --project=PROJECT_ID \
            --location=LOCATION \
            --service=SERVICE

    See https://cloud.google.com/iam/docs/managing-policies for details of
    policy role and member types.

POSITIONAL ARGUMENTS
     Backup resource - Backup for which to remove the IAM policy from. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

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

       --location=LOCATION
          The location of the Dataproc Metastore service.

          If not specified, will use default metastore/location.

          To set the location attribute:
          + provide the argument backup on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property metastore/location.

       --service=SERVICE
          The identifier of the Dataproc Metastore service

          To set the service attribute:
          + provide the argument backup on the command line with a fully
            specified name;
          + provide the argument --service on the command line.

REQUIRED FLAGS
     --member=PRINCIPAL
        The principal to remove the binding for. Should be of the form
        user|group|serviceAccount:email or domain:domain.

        Examples: user:test-user@example.com, group:admins@example.com,
        serviceAccount:SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com, or
        domain:example.com.

        Deleted principals have an additional deleted: prefix and a ?uid=UID
        suffix, where UID is a unique identifier for the principal. Example:
        deleted:user:test-user@example.com?uid=123456789012345678901.

        Some resources also accept the following special values:
        * allUsers - Special identifier that represents anyone who is on the
          internet, with or without a Google account.
        * allAuthenticatedUsers - Special identifier that represents anyone
          who is authenticated with a Google account or a service account.

     --role=ROLE
        The role to remove the principal from.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the metastore/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/dataproc-metastore/docs

NOTES
    These variants are also available:

        $ gcloud alpha metastore services backups remove-iam-policy-binding

        $ gcloud beta metastore services backups remove-iam-policy-binding
```

### gcloud metastore services backups set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud metastore services backups set-iam-policy - set the IAM policy for a
        backup

SYNOPSIS
    gcloud metastore services backups set-iam-policy
        (BACKUP : --location=LOCATION --service=SERVICE) POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Sets the IAM policy for the given backup as defined in a JSON or YAML file.

    See https://cloud.google.com/iam/docs/managing-policies for details of the
    policy file format and contents.

POSITIONAL ARGUMENTS
     Backup resource - Backup for which to display the IAM policy. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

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

       --location=LOCATION
          The location of the Dataproc Metastore service.

          If not specified, will use default metastore/location.

          To set the location attribute:
          + provide the argument backup on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property metastore/location.

       --service=SERVICE
          The identifier of the Dataproc Metastore service

          To set the service attribute:
          + provide the argument backup on the command line with a fully
            specified name;
          + provide the argument --service on the command line.

     POLICY_FILE
        Path to a local JSON or YAML formatted file containing a valid policy.

        The output of the get-iam-policy command is a valid file, as is any
        JSON or YAML file conforming to the structure of a Policy
        (https://cloud.google.com/iam/reference/rest/v1/Policy).

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the metastore/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/dataproc-metastore/docs

NOTES
    These variants are also available:

        $ gcloud alpha metastore services backups set-iam-policy

        $ gcloud beta metastore services backups set-iam-policy
```

Adapted (not in the official docs): read-only example in place of the removed `set-iam-policy` example; it shows the current IAM policy of the same resource and changes nothing (see Notes).

```bash
gcloud metastore services backups get-iam-policy BACKUP_ID \
    --project=PROJECT_ID \
    --location=LOCATION \
    --service=SERVICE
```

### gcloud beta metastore services backups add-iam-policy-binding

```text
NAME
    gcloud beta metastore services backups add-iam-policy-binding - add an IAM
        policy binding to a backup

SYNOPSIS
    gcloud beta metastore services backups add-iam-policy-binding
        (BACKUP : --location=LOCATION --service=SERVICE) --member=PRINCIPAL
        --role=ROLE [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta metastore services backups create

```text
NAME
    gcloud beta metastore services backups create - backup a service

SYNOPSIS
    gcloud beta metastore services backups create
        (BACKUP : --location=LOCATION --service=SERVICE) [--async]
        [--description=DESCRIPTION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta metastore services backups delete

```text
NAME
    gcloud beta metastore services backups delete - delete a service backup

SYNOPSIS
    gcloud beta metastore services backups delete
        (BACKUP : --location=LOCATION --service=SERVICE) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta metastore services backups describe

```text
NAME
    gcloud beta metastore services backups describe - describe a backup

SYNOPSIS
    gcloud beta metastore services backups describe
        (BACKUP : --location=LOCATION --service=SERVICE) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta metastore services backups get-iam-policy

```text
NAME
    gcloud beta metastore services backups get-iam-policy - get the IAM policy
        for the backup

SYNOPSIS
    gcloud beta metastore services backups get-iam-policy
        (BACKUP : --location=LOCATION --service=SERVICE) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta metastore services backups list

```text
NAME
    gcloud beta metastore services backups list - list backups under a Dataproc
        Metastore service

SYNOPSIS
    gcloud beta metastore services backups list
        (--service=SERVICE : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta metastore services backups remove-iam-policy-binding

```text
NAME
    gcloud beta metastore services backups remove-iam-policy-binding - remove
        an IAM policy binding from a backup

SYNOPSIS
    gcloud beta metastore services backups remove-iam-policy-binding
        (BACKUP : --location=LOCATION --service=SERVICE) --member=PRINCIPAL
        --role=ROLE [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta metastore services backups set-iam-policy

```text
NAME
    gcloud beta metastore services backups set-iam-policy - set the IAM policy
        for a backup

SYNOPSIS
    gcloud beta metastore services backups set-iam-policy
        (BACKUP : --location=LOCATION --service=SERVICE) POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha metastore services backups add-iam-policy-binding

```text
NAME
    gcloud alpha metastore services backups add-iam-policy-binding - add an IAM
        policy binding to a backup

SYNOPSIS
    gcloud alpha metastore services backups add-iam-policy-binding
        (BACKUP : --location=LOCATION --service=SERVICE) --member=PRINCIPAL
        --role=ROLE [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha metastore services backups create

```text
NAME
    gcloud alpha metastore services backups create - backup a service

SYNOPSIS
    gcloud alpha metastore services backups create
        (BACKUP : --location=LOCATION --service=SERVICE) [--async]
        [--description=DESCRIPTION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha metastore services backups delete

```text
NAME
    gcloud alpha metastore services backups delete - delete a service backup

SYNOPSIS
    gcloud alpha metastore services backups delete
        (BACKUP : --location=LOCATION --service=SERVICE) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha metastore services backups describe

```text
NAME
    gcloud alpha metastore services backups describe - describe a backup

SYNOPSIS
    gcloud alpha metastore services backups describe
        (BACKUP : --location=LOCATION --service=SERVICE) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha metastore services backups get-iam-policy

```text
NAME
    gcloud alpha metastore services backups get-iam-policy - get the IAM policy
        for the backup

SYNOPSIS
    gcloud alpha metastore services backups get-iam-policy
        (BACKUP : --location=LOCATION --service=SERVICE) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha metastore services backups list

```text
NAME
    gcloud alpha metastore services backups list - list backups under a
        Dataproc Metastore service

SYNOPSIS
    gcloud alpha metastore services backups list
        (--service=SERVICE : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha metastore services backups remove-iam-policy-binding

```text
NAME
    gcloud alpha metastore services backups remove-iam-policy-binding - remove
        an IAM policy binding from a backup

SYNOPSIS
    gcloud alpha metastore services backups remove-iam-policy-binding
        (BACKUP : --location=LOCATION --service=SERVICE) --member=PRINCIPAL
        --role=ROLE [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha metastore services backups set-iam-policy

```text
NAME
    gcloud alpha metastore services backups set-iam-policy - set the IAM policy
        for a backup

SYNOPSIS
    gcloud alpha metastore services backups set-iam-policy
        (BACKUP : --location=LOCATION --service=SERVICE) POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud metastore services backups add-iam-policy-binding` | `BACKUP` | POSITIONAL ARGUMENTS | ID of the backup or fully qualified identifier for the backup. |
| `gcloud metastore services backups add-iam-policy-binding` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataproc Metastore service. |
| `gcloud metastore services backups add-iam-policy-binding` | `--service=SERVICE` | POSITIONAL ARGUMENTS | The identifier of the Dataproc Metastore service |
| `gcloud metastore services backups add-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to add the binding for. |
| `gcloud metastore services backups add-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | Role name to assign to the principal. |
| `gcloud metastore services backups create` | `BACKUP` | POSITIONAL ARGUMENTS | ID of the backup or fully qualified identifier for the backup. |
| `gcloud metastore services backups create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataproc Metastore service. |
| `gcloud metastore services backups create` | `--service=SERVICE` | POSITIONAL ARGUMENTS | The identifier of the Dataproc Metastore service |
| `gcloud metastore services backups create` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud metastore services backups create` | `--description=DESCRIPTION` | FLAGS | The description of this backup. |
| `gcloud metastore services backups delete` | `BACKUP` | POSITIONAL ARGUMENTS | ID of the backup or fully qualified identifier for the backup. |
| `gcloud metastore services backups delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataproc Metastore service. |
| `gcloud metastore services backups delete` | `--service=SERVICE` | POSITIONAL ARGUMENTS | The identifier of the Dataproc Metastore service |
| `gcloud metastore services backups delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud metastore services backups describe` | `BACKUP` | POSITIONAL ARGUMENTS | ID of the backup or fully qualified identifier for the backup. |
| `gcloud metastore services backups describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataproc Metastore service. |
| `gcloud metastore services backups describe` | `--service=SERVICE` | POSITIONAL ARGUMENTS | The identifier of the Dataproc Metastore service |
| `gcloud metastore services backups get-iam-policy` | `BACKUP` | POSITIONAL ARGUMENTS | ID of the backup or fully qualified identifier for the backup. |
| `gcloud metastore services backups get-iam-policy` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataproc Metastore service. |
| `gcloud metastore services backups get-iam-policy` | `--service=SERVICE` | POSITIONAL ARGUMENTS | The identifier of the Dataproc Metastore service |
| `gcloud metastore services backups get-iam-policy` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud metastore services backups get-iam-policy` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud metastore services backups get-iam-policy` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud metastore services backups get-iam-policy` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud metastore services backups list` | `--service=SERVICE` | REQUIRED FLAGS | ID of the service or fully qualified identifier for the service. |
| `gcloud metastore services backups list` | `--location=LOCATION` | REQUIRED FLAGS | The location of the Dataproc Metastore service. |
| `gcloud metastore services backups list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud metastore services backups list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud metastore services backups list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud metastore services backups list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud metastore services backups list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud metastore services backups remove-iam-policy-binding` | `BACKUP` | POSITIONAL ARGUMENTS | ID of the backup or fully qualified identifier for the backup. |
| `gcloud metastore services backups remove-iam-policy-binding` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataproc Metastore service. |
| `gcloud metastore services backups remove-iam-policy-binding` | `--service=SERVICE` | POSITIONAL ARGUMENTS | The identifier of the Dataproc Metastore service |
| `gcloud metastore services backups remove-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to remove the binding for. |
| `gcloud metastore services backups remove-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | The role to remove the principal from. |
| `gcloud metastore services backups set-iam-policy` | `BACKUP` | POSITIONAL ARGUMENTS | ID of the backup or fully qualified identifier for the backup. |
| `gcloud metastore services backups set-iam-policy` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataproc Metastore service. |
| `gcloud metastore services backups set-iam-policy` | `--service=SERVICE` | POSITIONAL ARGUMENTS | The identifier of the Dataproc Metastore service |
| `gcloud metastore services backups set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (IAM policy examples): the `add-iam-policy-binding` / `remove-iam-policy-binding` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and a same-named resource in another project could get the binding changed; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name). Existing resources that these examples name with fixed names (such as `my-auth-provider`) are written as placeholders (`BACKUP_ID`), also in their descriptions.
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`BACKUP_ID`, `SERVICE_ID`), also in their descriptions. Examples that omit the `--location` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Corrected from the official docs (IAM policy examples): the `get-iam-policy` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `test-user@gmail.com`, `test123@example.domain.com`, `domain:example.domain.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `test-user@example.com` for `test-user@gmail.com`, `SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com` for `test123@example.domain.com`, `domain:example.com` for `domain:example.domain.com`.
- Corrected from the official docs (IAM policy examples): the IAM examples in `gcloud help` use `test-user@gmail.com`, an address on a real email domain rather than a reserved example domain, so running them unchanged `add-iam-policy-binding` would grant the role to the account if it exists and `remove-iam-policy-binding` would remove a matching existing binding, revoking the account's access; the examples here use `PRINCIPAL_EMAIL` for `test-user@gmail.com` (replace it with the principal you have approval to change).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` / `get-iam-policy` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it. Those that omit the `--location` that the SYNOPSIS requires with the short ID (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Corrected from the official docs (read-only examples): read-only examples that name the resource by a short ID omit `--location`, which the SYNOPSIS requires with it (gcloud 593.0.0 otherwise fails with "Error parsing [...]"); the examples here add `--location=LOCATION` and leave the project as the help gives it.
- Corrected from the official docs (IAM policy examples): the `gcloud metastore services backups add-iam-policy-binding` / `gcloud metastore services backups get-iam-policy` / `gcloud metastore services backups remove-iam-policy-binding` examples name the resource by a short ID and omit `--location` / `--service`, which the SYNOPSIS requires with it (the "To set the ... attribute" list of the help gives only a fully specified name, the flag or a property, and no default); these examples here add `--location=LOCATION`, `--service=SERVICE` (Adapted).
- Caution (not in the official docs): the DESCRIPTION of `gcloud metastore services backups get-iam-policy` says "The "etag" field should be removed to be used as set-iam-policy input". The `Policy` schema of the Dataproc Metastore API (`metastore` v1 Discovery document, revision 20260916) says "etag is used for optimistic concurrency control as a way to help prevent simultaneous updates of a policy from overwriting each other.", "systems are expected to put that etag in the request to setIamPolicy to ensure that their change will be applied to the same version of the policy." and "If you use IAM Conditions, you must include the etag field whenever you call setIamPolicy." This page keeps the help text verbatim and adds the Caution line before it; the `set-iam-policy` examples of the same group are removed (see the Removed line where the page has one). To replace a whole policy, keep the `etag` from `get-iam-policy` and follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies).
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/metastore/services/backups (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
