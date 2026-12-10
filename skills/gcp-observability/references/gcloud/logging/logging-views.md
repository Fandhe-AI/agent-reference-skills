---
source: https://docs.cloud.google.com/sdk/gcloud/reference/logging/views
---

# gcloud logging views

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud logging views add-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains, use the `ROLE_ID` placeholder, also in their descriptions, for role IDs that are not in the IAM roles reference (Notes) and name the existing resources with placeholders (`BUCKET_ID`, `VIEW_ID`), also in their descriptions; the other email addresses and domains on real email domains use the reserved `example.com` domain; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud logging views add-iam-policy-binding - add IAM policy binding to a
        log view

SYNOPSIS
    gcloud logging views add-iam-policy-binding VIEW_ID --bucket=BUCKET
        --location=LOCATION --member=PRINCIPAL --role=ROLE
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [--condition=[KEY=VALUE,...] | --condition-from-file=PATH_TO_FILE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Add IAM policy binding to a log view.

EXAMPLES
    To add an IAM policy binding for the role 'ROLE_ID' for the user
    'PRINCIPAL_EMAIL' on VIEW_ID, run:

        $ gcloud logging views add-iam-policy-binding VIEW_ID \
            --member='user:PRINCIPAL_EMAIL' --role='ROLE_ID' \
            --bucket=BUCKET_ID --location=global \
            --project=PROJECT_ID

    To add a binding with a condition, run:

        $ gcloud logging views add-iam-policy-binding VIEW_ID \
            --member='user:PRINCIPAL_EMAIL' --role='ROLE_ID' \
            --bucket=BUCKET_ID --location=global \
            --condition=expression=[expression],title=[title],description=[description] \
            --project=PROJECT_ID

    See https://cloud.google.com/iam/docs/managing-policies for details about
    IAM policies and member types.

POSITIONAL ARGUMENTS
     VIEW_ID
        ID of the view that contains the IAM policy.

REQUIRED FLAGS
     --bucket=BUCKET
        ID of the bucket that contains the view.

     --location=LOCATION
        Location of the bucket that contains the view.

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

OPTIONAL FLAGS
     At most one of these can be specified:

       --billing-account=BILLING_ACCOUNT_ID
          Billing account of the view that contains the IAM policy.

       --folder=FOLDER_ID
          Folder of the view that contains the IAM policy.

       --organization=ORGANIZATION_ID
          Organization of the view that contains the IAM policy.

       --project=PROJECT_ID
          Project of the view that contains the IAM policy.

          The Google Cloud project ID to use for this invocation. If omitted,
          then the current project is assumed; the current project can be
          listed using gcloud config list --format='text(core.project)' and can
          be set using gcloud config set project PROJECTID.

          --project and its fallback core/project property play two roles in
          the invocation: they specify both the project of the resource to
          operate on, and the project for API enablement checks, quota, and
          billing. To specify a different project for quota and billing, use
          the --billing-project flag or the billing/quota_project property.

     At most one of these can be specified:

       --condition=[KEY=VALUE,...]
          A condition to include in the binding. When the condition is
          explicitly specified as None (--condition=None), a binding without a
          condition is added. When the condition is specified and is not None,
          --role cannot be a basic role. Basic roles are roles/editor,
          roles/owner, and roles/viewer. For more on conditions, refer to the
          conditions overview guide:
          https://cloud.google.com/iam/docs/conditions-overview

          When using the --condition flag, include the following key-value
          pairs:

           expression
              (Required) Condition expression that evaluates to True or False.
              This uses a subset of Common Expression Language syntax.

              If the condition expression includes a comma, use a different
              delimiter to separate the key-value pairs. Specify the delimiter
              before listing the key-value pairs. For example, to specify a
              colon (:) as the delimiter, do the following:
              --condition=^:^title=TITLE:expression=EXPRESSION. For more
              information, see
              https://cloud.google.com/sdk/gcloud/reference/topic/escaping.

           title
              (Required) A short string describing the purpose of the
              expression.

           description
              (Optional) Additional description for the expression.

       --condition-from-file=PATH_TO_FILE
          Path to a local JSON or YAML file that defines the condition. To see
          available fields, see the help for --condition. Use a full or
          relative path to a local file containing the value of condition.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud logging views create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`BUCKET_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud logging views create - create a log view on a log bucket

SYNOPSIS
    gcloud logging views create VIEW_ID --bucket=BUCKET --location=LOCATION
        [--description=DESCRIPTION] [--log-filter=LOG_FILTER]
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a view that matches all Google Compute Engine logs in a bucket,
    run:

        $ gcloud logging views create my-view --bucket=BUCKET_ID \
            --location=global --log-filter='resource.type="gce_instance"' \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     VIEW_ID
        ID of the view to create.

REQUIRED FLAGS
     --bucket=BUCKET
        ID of the bucket that will hold the view

     --location=LOCATION
        Location of the bucket that will hold the view.

OPTIONAL FLAGS
     --description=DESCRIPTION
        A textual description for the view.

     --log-filter=LOG_FILTER
        A filter for the view.

     At most one of these can be specified:

       --billing-account=BILLING_ACCOUNT_ID
          Billing account of the view to create.

       --folder=FOLDER_ID
          Folder of the view to create.

       --organization=ORGANIZATION_ID
          Organization of the view to create.

       --project=PROJECT_ID
          Project of the view to create.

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

        $ gcloud alpha logging views create

        $ gcloud beta logging views create
```

### gcloud logging views delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`BUCKET_ID`, `VIEW_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud logging views delete - delete a view

SYNOPSIS
    gcloud logging views delete VIEW_ID --bucket=BUCKET --location=LOCATION
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Deletes a view on a bucket.

EXAMPLES
    To delete a view on a bucket, run:

        $ gcloud logging views delete VIEW_ID --bucket=BUCKET_ID \
           --location=global \
           --project=PROJECT_ID

POSITIONAL ARGUMENTS
     VIEW_ID
        ID of the view to delete.

REQUIRED FLAGS
     --bucket=BUCKET
        ID of bucket

     --location=LOCATION
        Location of the bucket.

OPTIONAL FLAGS
     At most one of these can be specified:

       --billing-account=BILLING_ACCOUNT_ID
          Billing account of the view to delete.

       --folder=FOLDER_ID
          Folder of the view to delete.

       --organization=ORGANIZATION_ID
          Organization of the view to delete.

       --project=PROJECT_ID
          Project of the view to delete.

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

        $ gcloud alpha logging views delete

        $ gcloud beta logging views delete
```

### gcloud logging views describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`BUCKET_ID`, `VIEW_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud logging views describe - display information about a view

SYNOPSIS
    gcloud logging views describe VIEW_ID --bucket=BUCKET --location=LOCATION
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Displays information about a log view.

EXAMPLES
    To describe a view in a project, run:

        $ gcloud logging views describe VIEW_ID --bucket=BUCKET_ID \
           --location=global \
           --project=PROJECT_ID

POSITIONAL ARGUMENTS
     VIEW_ID
        Id of the view to describe.

REQUIRED FLAGS
     --bucket=BUCKET
        ID of bucket

     --location=LOCATION
        Location of the bucket.

OPTIONAL FLAGS
     At most one of these can be specified:

       --billing-account=BILLING_ACCOUNT_ID
          Billing account of the view to describe.

       --folder=FOLDER_ID
          Folder of the view to describe.

       --organization=ORGANIZATION_ID
          Organization of the view to describe.

       --project=PROJECT_ID
          Project of the view to describe.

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

        $ gcloud alpha logging views describe

        $ gcloud beta logging views describe
```

### gcloud logging views get-iam-policy

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the `get-iam-policy` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`BUCKET_ID`, `VIEW_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud logging views get-iam-policy - display the IAM policy for a view

SYNOPSIS
    gcloud logging views get-iam-policy VIEW_ID --bucket=BUCKET
        --location=LOCATION
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get the IAM policy for a view.

EXAMPLES
    To describe a view in a project, run:

        $ gcloud logging views get-iam-policy VIEW_ID --bucket=BUCKET_ID \
           --location=global \
           --project=PROJECT_ID

POSITIONAL ARGUMENTS
     VIEW_ID
        ID of the view to fetch IAM policy

REQUIRED FLAGS
     --bucket=BUCKET
        ID of the bucket that holds the view.

     --location=LOCATION
        Location of the bucket that contains the view

OPTIONAL FLAGS
     At most one of these can be specified:

       --billing-account=BILLING_ACCOUNT_ID
          Billing account of the view to fetch IAM policy.

       --folder=FOLDER_ID
          Folder of the view to fetch IAM policy.

       --organization=ORGANIZATION_ID
          Organization of the view to fetch IAM policy.

       --project=PROJECT_ID
          Project of the view to fetch IAM policy.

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
```

### gcloud logging views list

Adapted (not in the official docs): in this help text, the `gcloud logging views list` example adds the arguments that the SYNOPSIS requires (`--bucket=BUCKET --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud logging views list - list the defined views

SYNOPSIS
    gcloud logging views list --bucket=BUCKET --location=LOCATION
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Lists the views defined on a bucket.

EXAMPLES
    To list the views defined on a bucket, run:

        $ gcloud logging views list --bucket=BUCKET --location=LOCATION --project=PROJECT_ID

REQUIRED FLAGS
     --bucket=BUCKET
        ID of bucket

     --location=LOCATION
        Location of the specified bucket

FLAGS
     At most one of these can be specified:

       --billing-account=BILLING_ACCOUNT_ID
          Billing account of the views to list.

       --folder=FOLDER_ID
          Folder of the views to list.

       --organization=ORGANIZATION_ID
          Organization of the views to list.

       --project=PROJECT_ID
          Project of the views to list.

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

        $ gcloud alpha logging views list

        $ gcloud beta logging views list
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud logging views list \
    --bucket=BUCKET \
    --location=LOCATION \
    --project=PROJECT_ID
```

### gcloud logging views remove-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains, use the `ROLE_ID` placeholder, also in their descriptions, for role IDs that are not in the IAM roles reference (Notes) and name the existing resources with placeholders (`BUCKET_ID`, `VIEW_ID`), also in their descriptions; the other email addresses and domains on real email domains use the reserved `example.com` domain; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud logging views remove-iam-policy-binding - remove IAM policy binding
        to a log view

SYNOPSIS
    gcloud logging views remove-iam-policy-binding VIEW_ID --bucket=BUCKET
        --location=LOCATION --member=PRINCIPAL --role=ROLE
        [--all | --condition=[KEY=VALUE,...]
          | --condition-from-file=PATH_TO_FILE]
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Remove IAM policy binding to a log view.

EXAMPLES
    To remove an IAM policy binding for the role 'ROLE_ID' for the user
    'PRINCIPAL_EMAIL' on VIEW_ID, run:

        $ gcloud logging views remove-iam-policy-binding VIEW_ID \
            --member='user:PRINCIPAL_EMAIL' --role='ROLE_ID' \
            --bucket=BUCKET_ID --location=global \
            --project=PROJECT_ID

    To remove a binding with a condition, run:

        $ gcloud logging views remove-iam-policy-binding VIEW_ID \
            --member='user:PRINCIPAL_EMAIL' --role='ROLE_ID' \
            --bucket=BUCKET_ID --location=global \
            --condition=expression=[expression],title=[title],description=[description] \
            --project=PROJECT_ID

    See https://cloud.google.com/iam/docs/managing-policies for details about
    IAM policies and member types.

POSITIONAL ARGUMENTS
     VIEW_ID
        ID of the view that contains the IAM policy.

REQUIRED FLAGS
     --bucket=BUCKET
        ID of the bucket that contains the view.

     --location=LOCATION
        Location of the bucket that contains the view.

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

OPTIONAL FLAGS
     At most one of these can be specified:

       --all
          Remove all bindings with this role and principal, irrespective of any
          conditions.

       --condition=[KEY=VALUE,...]
          The condition of the binding that you want to remove. When the
          condition is explicitly specified as None (--condition=None), a
          binding without a condition is removed. Otherwise, only a binding
          with a condition that exactly matches the specified condition
          (including the optional description) is removed. For more on
          conditions, refer to the conditions overview guide:
          https://cloud.google.com/iam/docs/conditions-overview

          When using the --condition flag, include the following key-value
          pairs:

           expression
              (Required) Condition expression that evaluates to True or False.
              This uses a subset of Common Expression Language syntax.

              If the condition expression includes a comma, use a different
              delimiter to separate the key-value pairs. Specify the delimiter
              before listing the key-value pairs. For example, to specify a
              colon (:) as the delimiter, do the following:
              --condition=^:^title=TITLE:expression=EXPRESSION. For more
              information, see
              https://cloud.google.com/sdk/gcloud/reference/topic/escaping.

           title
              (Required) A short string describing the purpose of the
              expression.

           description
              (Optional) Additional description for the expression.

       --condition-from-file=PATH_TO_FILE
          Path to a local JSON or YAML file that defines the condition. To see
          available fields, see the help for --condition. Use a full or
          relative path to a local file containing the value of condition.

     At most one of these can be specified:

       --billing-account=BILLING_ACCOUNT_ID
          Billing account of the view that contains the IAM policy.

       --folder=FOLDER_ID
          Folder of the view that contains the IAM policy.

       --organization=ORGANIZATION_ID
          Organization of the view that contains the IAM policy.

       --project=PROJECT_ID
          Project of the view that contains the IAM policy.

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
```

### gcloud logging views set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud logging views set-iam-policy - set IAM policy for a view

SYNOPSIS
    gcloud logging views set-iam-policy VIEW_ID POLICY_FILE --bucket=BUCKET
        --location=LOCATION
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Set an IAM policy for a view.

POSITIONAL ARGUMENTS
     VIEW_ID
        ID of the view to set IAM policy.

     POLICY_FILE
        Path to a local JSON or YAML formatted file containing a valid policy.

        The output of the get-iam-policy command is a valid file, as is any
        JSON or YAML file conforming to the structure of a Policy
        (https://cloud.google.com/iam/reference/rest/v1/Policy).

REQUIRED FLAGS
     --bucket=BUCKET
        ID of the bucket that contains the view.

     --location=LOCATION
        Location of the bucket that contains the view.

OPTIONAL FLAGS
     At most one of these can be specified:

       --billing-account=BILLING_ACCOUNT_ID
          Billing account of the view to set IAM policy.

       --folder=FOLDER_ID
          Folder of the view to set IAM policy.

       --organization=ORGANIZATION_ID
          Organization of the view to set IAM policy.

       --project=PROJECT_ID
          Project of the view to set IAM policy.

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
```

Adapted (not in the official docs): read-only example in place of the removed `set-iam-policy` example; it shows the current IAM policy of the same resource and changes nothing (see Notes).

```bash
gcloud logging views get-iam-policy VIEW_ID \
    --bucket=BUCKET_ID \
    --location=global \
    --project=PROJECT_ID
```

### gcloud logging views update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`BUCKET_ID`, `VIEW_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud logging views update - update a view

SYNOPSIS
    gcloud logging views update VIEW_ID --bucket=BUCKET --location=LOCATION
        [--description=DESCRIPTION] [--log-filter=LOG_FILTER]
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Updates the properties of a view.

EXAMPLES
    To update a view in your project, run:

        $ gcloud logging views update VIEW_ID --bucket=BUCKET_ID \
           --location=global --description=my-new-description \
           --project=PROJECT_ID

POSITIONAL ARGUMENTS
     VIEW_ID
        Id of the view to update.

REQUIRED FLAGS
     --bucket=BUCKET
        ID of the bucket that holds the view

     --location=LOCATION
        Location of the bucket that contains the view.

OPTIONAL FLAGS
     --description=DESCRIPTION
        New description for the view.

     --log-filter=LOG_FILTER
        New filter for the view.

     At most one of these can be specified:

       --billing-account=BILLING_ACCOUNT_ID
          Billing account of the view to update.

       --folder=FOLDER_ID
          Folder of the view to update.

       --organization=ORGANIZATION_ID
          Organization of the view to update.

       --project=PROJECT_ID
          Project of the view to update.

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

        $ gcloud alpha logging views update

        $ gcloud beta logging views update
```

### gcloud beta logging views create

```text
NAME
    gcloud beta logging views create - create a log view on a log bucket

SYNOPSIS
    gcloud beta logging views create VIEW_ID --bucket=BUCKET
        --location=LOCATION [--description=DESCRIPTION]
        [--log-filter=LOG_FILTER]
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta logging views delete

```text
NAME
    gcloud beta logging views delete - delete a view

SYNOPSIS
    gcloud beta logging views delete VIEW_ID --bucket=BUCKET
        --location=LOCATION
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta logging views describe

```text
NAME
    gcloud beta logging views describe - display information about a view

SYNOPSIS
    gcloud beta logging views describe VIEW_ID --bucket=BUCKET
        --location=LOCATION
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta logging views list

```text
NAME
    gcloud beta logging views list - list the defined views

SYNOPSIS
    gcloud beta logging views list --bucket=BUCKET --location=LOCATION
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta logging views update

```text
NAME
    gcloud beta logging views update - update a view

SYNOPSIS
    gcloud beta logging views update VIEW_ID --bucket=BUCKET
        --location=LOCATION [--description=DESCRIPTION]
        [--log-filter=LOG_FILTER]
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha logging views create

```text
NAME
    gcloud alpha logging views create - create a log view on a log bucket

SYNOPSIS
    gcloud alpha logging views create VIEW_ID --bucket=BUCKET
        --location=LOCATION [--description=DESCRIPTION]
        [--log-filter=LOG_FILTER]
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha logging views delete

```text
NAME
    gcloud alpha logging views delete - delete a view

SYNOPSIS
    gcloud alpha logging views delete VIEW_ID --bucket=BUCKET
        --location=LOCATION
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha logging views describe

```text
NAME
    gcloud alpha logging views describe - display information about a view

SYNOPSIS
    gcloud alpha logging views describe VIEW_ID --bucket=BUCKET
        --location=LOCATION
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha logging views list

```text
NAME
    gcloud alpha logging views list - list the defined views

SYNOPSIS
    gcloud alpha logging views list --bucket=BUCKET --location=LOCATION
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha logging views update

```text
NAME
    gcloud alpha logging views update - update a view

SYNOPSIS
    gcloud alpha logging views update VIEW_ID --bucket=BUCKET
        --location=LOCATION [--description=DESCRIPTION]
        [--log-filter=LOG_FILTER]
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud logging views add-iam-policy-binding` | `VIEW_ID` | POSITIONAL ARGUMENTS | ID of the view that contains the IAM policy. |
| `gcloud logging views add-iam-policy-binding` | `--bucket=BUCKET` | REQUIRED FLAGS | ID of the bucket that contains the view. |
| `gcloud logging views add-iam-policy-binding` | `--location=LOCATION` | REQUIRED FLAGS | Location of the bucket that contains the view. |
| `gcloud logging views add-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to add the binding for. |
| `gcloud logging views add-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | Role name to assign to the principal. |
| `gcloud logging views add-iam-policy-binding` | `--billing-account=BILLING_ACCOUNT_ID` | OPTIONAL FLAGS | Billing account of the view that contains the IAM policy. |
| `gcloud logging views add-iam-policy-binding` | `--folder=FOLDER_ID` | OPTIONAL FLAGS | Folder of the view that contains the IAM policy. |
| `gcloud logging views add-iam-policy-binding` | `--organization=ORGANIZATION_ID` | OPTIONAL FLAGS | Organization of the view that contains the IAM policy. |
| `gcloud logging views add-iam-policy-binding` | `--project=PROJECT_ID` | OPTIONAL FLAGS | Project of the view that contains the IAM policy. |
| `gcloud logging views add-iam-policy-binding` | `--condition=[KEY=VALUE,...]` | OPTIONAL FLAGS | A condition to include in the binding. |
| `gcloud logging views add-iam-policy-binding` | `--condition-from-file=PATH_TO_FILE` | OPTIONAL FLAGS | Path to a local JSON or YAML file that defines the condition. |
| `gcloud logging views create` | `VIEW_ID` | POSITIONAL ARGUMENTS | ID of the view to create. |
| `gcloud logging views create` | `--bucket=BUCKET` | REQUIRED FLAGS | ID of the bucket that will hold the view |
| `gcloud logging views create` | `--location=LOCATION` | REQUIRED FLAGS | Location of the bucket that will hold the view. |
| `gcloud logging views create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | A textual description for the view. |
| `gcloud logging views create` | `--log-filter=LOG_FILTER` | OPTIONAL FLAGS | A filter for the view. |
| `gcloud logging views create` | `--billing-account=BILLING_ACCOUNT_ID` | OPTIONAL FLAGS | Billing account of the view to create. |
| `gcloud logging views create` | `--folder=FOLDER_ID` | OPTIONAL FLAGS | Folder of the view to create. |
| `gcloud logging views create` | `--organization=ORGANIZATION_ID` | OPTIONAL FLAGS | Organization of the view to create. |
| `gcloud logging views create` | `--project=PROJECT_ID` | OPTIONAL FLAGS | Project of the view to create. |
| `gcloud logging views delete` | `VIEW_ID` | POSITIONAL ARGUMENTS | ID of the view to delete. |
| `gcloud logging views delete` | `--bucket=BUCKET` | REQUIRED FLAGS | ID of bucket |
| `gcloud logging views delete` | `--location=LOCATION` | REQUIRED FLAGS | Location of the bucket. |
| `gcloud logging views delete` | `--billing-account=BILLING_ACCOUNT_ID` | OPTIONAL FLAGS | Billing account of the view to delete. |
| `gcloud logging views delete` | `--folder=FOLDER_ID` | OPTIONAL FLAGS | Folder of the view to delete. |
| `gcloud logging views delete` | `--organization=ORGANIZATION_ID` | OPTIONAL FLAGS | Organization of the view to delete. |
| `gcloud logging views delete` | `--project=PROJECT_ID` | OPTIONAL FLAGS | Project of the view to delete. |
| `gcloud logging views describe` | `VIEW_ID` | POSITIONAL ARGUMENTS | Id of the view to describe. |
| `gcloud logging views describe` | `--bucket=BUCKET` | REQUIRED FLAGS | ID of bucket |
| `gcloud logging views describe` | `--location=LOCATION` | REQUIRED FLAGS | Location of the bucket. |
| `gcloud logging views describe` | `--billing-account=BILLING_ACCOUNT_ID` | OPTIONAL FLAGS | Billing account of the view to describe. |
| `gcloud logging views describe` | `--folder=FOLDER_ID` | OPTIONAL FLAGS | Folder of the view to describe. |
| `gcloud logging views describe` | `--organization=ORGANIZATION_ID` | OPTIONAL FLAGS | Organization of the view to describe. |
| `gcloud logging views describe` | `--project=PROJECT_ID` | OPTIONAL FLAGS | Project of the view to describe. |
| `gcloud logging views get-iam-policy` | `VIEW_ID` | POSITIONAL ARGUMENTS | ID of the view to fetch IAM policy |
| `gcloud logging views get-iam-policy` | `--bucket=BUCKET` | REQUIRED FLAGS | ID of the bucket that holds the view. |
| `gcloud logging views get-iam-policy` | `--location=LOCATION` | REQUIRED FLAGS | Location of the bucket that contains the view |
| `gcloud logging views get-iam-policy` | `--billing-account=BILLING_ACCOUNT_ID` | OPTIONAL FLAGS | Billing account of the view to fetch IAM policy. |
| `gcloud logging views get-iam-policy` | `--folder=FOLDER_ID` | OPTIONAL FLAGS | Folder of the view to fetch IAM policy. |
| `gcloud logging views get-iam-policy` | `--organization=ORGANIZATION_ID` | OPTIONAL FLAGS | Organization of the view to fetch IAM policy. |
| `gcloud logging views get-iam-policy` | `--project=PROJECT_ID` | OPTIONAL FLAGS | Project of the view to fetch IAM policy. |
| `gcloud logging views list` | `--bucket=BUCKET` | REQUIRED FLAGS | ID of bucket |
| `gcloud logging views list` | `--location=LOCATION` | REQUIRED FLAGS | Location of the specified bucket |
| `gcloud logging views list` | `--billing-account=BILLING_ACCOUNT_ID` | FLAGS | Billing account of the views to list. |
| `gcloud logging views list` | `--folder=FOLDER_ID` | FLAGS | Folder of the views to list. |
| `gcloud logging views list` | `--organization=ORGANIZATION_ID` | FLAGS | Organization of the views to list. |
| `gcloud logging views list` | `--project=PROJECT_ID` | FLAGS | Project of the views to list. |
| `gcloud logging views list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud logging views list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud logging views list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud logging views list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud logging views list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud logging views remove-iam-policy-binding` | `VIEW_ID` | POSITIONAL ARGUMENTS | ID of the view that contains the IAM policy. |
| `gcloud logging views remove-iam-policy-binding` | `--bucket=BUCKET` | REQUIRED FLAGS | ID of the bucket that contains the view. |
| `gcloud logging views remove-iam-policy-binding` | `--location=LOCATION` | REQUIRED FLAGS | Location of the bucket that contains the view. |
| `gcloud logging views remove-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to remove the binding for. |
| `gcloud logging views remove-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | The role to remove the principal from. |
| `gcloud logging views remove-iam-policy-binding` | `--all` | OPTIONAL FLAGS | Remove all bindings with this role and principal, irrespective of any conditions. |
| `gcloud logging views remove-iam-policy-binding` | `--condition=[KEY=VALUE,...]` | OPTIONAL FLAGS | The condition of the binding that you want to remove. |
| `gcloud logging views remove-iam-policy-binding` | `--condition-from-file=PATH_TO_FILE` | OPTIONAL FLAGS | Path to a local JSON or YAML file that defines the condition. |
| `gcloud logging views remove-iam-policy-binding` | `--billing-account=BILLING_ACCOUNT_ID` | OPTIONAL FLAGS | Billing account of the view that contains the IAM policy. |
| `gcloud logging views remove-iam-policy-binding` | `--folder=FOLDER_ID` | OPTIONAL FLAGS | Folder of the view that contains the IAM policy. |
| `gcloud logging views remove-iam-policy-binding` | `--organization=ORGANIZATION_ID` | OPTIONAL FLAGS | Organization of the view that contains the IAM policy. |
| `gcloud logging views remove-iam-policy-binding` | `--project=PROJECT_ID` | OPTIONAL FLAGS | Project of the view that contains the IAM policy. |
| `gcloud logging views set-iam-policy` | `VIEW_ID` | POSITIONAL ARGUMENTS | ID of the view to set IAM policy. |
| `gcloud logging views set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |
| `gcloud logging views set-iam-policy` | `--bucket=BUCKET` | REQUIRED FLAGS | ID of the bucket that contains the view. |
| `gcloud logging views set-iam-policy` | `--location=LOCATION` | REQUIRED FLAGS | Location of the bucket that contains the view. |
| `gcloud logging views set-iam-policy` | `--billing-account=BILLING_ACCOUNT_ID` | OPTIONAL FLAGS | Billing account of the view to set IAM policy. |
| `gcloud logging views set-iam-policy` | `--folder=FOLDER_ID` | OPTIONAL FLAGS | Folder of the view to set IAM policy. |
| `gcloud logging views set-iam-policy` | `--organization=ORGANIZATION_ID` | OPTIONAL FLAGS | Organization of the view to set IAM policy. |
| `gcloud logging views set-iam-policy` | `--project=PROJECT_ID` | OPTIONAL FLAGS | Project of the view to set IAM policy. |
| `gcloud logging views update` | `VIEW_ID` | POSITIONAL ARGUMENTS | Id of the view to update. |
| `gcloud logging views update` | `--bucket=BUCKET` | REQUIRED FLAGS | ID of the bucket that holds the view |
| `gcloud logging views update` | `--location=LOCATION` | REQUIRED FLAGS | Location of the bucket that contains the view. |
| `gcloud logging views update` | `--description=DESCRIPTION` | OPTIONAL FLAGS | New description for the view. |
| `gcloud logging views update` | `--log-filter=LOG_FILTER` | OPTIONAL FLAGS | New filter for the view. |
| `gcloud logging views update` | `--billing-account=BILLING_ACCOUNT_ID` | OPTIONAL FLAGS | Billing account of the view to update. |
| `gcloud logging views update` | `--folder=FOLDER_ID` | OPTIONAL FLAGS | Folder of the view to update. |
| `gcloud logging views update` | `--organization=ORGANIZATION_ID` | OPTIONAL FLAGS | Organization of the view to update. |
| `gcloud logging views update` | `--project=PROJECT_ID` | OPTIONAL FLAGS | Project of the view to update. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (IAM policy examples): the `add-iam-policy-binding` / `remove-iam-policy-binding` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and a same-named resource in another project could get the binding changed; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name). Existing resources that these examples name with fixed names (such as `my-auth-provider`) are written as placeholders (`BUCKET_ID`, `VIEW_ID`), also in their descriptions.
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.
- Role ID: `gcloud help` writes `roles/my-role` in the example and its description, but it is not listed in the IAM roles reference pages of the gcp-* skills (generated from the roles-permissions pages retrieved 2026-11-14), so this page uses the `ROLE_ID` placeholder in both (Adapted); replace it with the ID of the role to grant or to remove.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`BUCKET_ID`, `VIEW_ID`), also in their descriptions.
- Corrected from the official docs (IAM policy examples): the `get-iam-policy` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (examples that give only the command): the example of `gcloud logging views list` (added: `--bucket=BUCKET --location=LOCATION`) in `gcloud help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `test-user@gmail.com`, `test123@example.domain.com`, `domain:example.domain.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `test-user@example.com` for `test-user@gmail.com`, `SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com` for `test123@example.domain.com`, `domain:example.com` for `domain:example.domain.com`.
- Corrected from the official docs (IAM policy examples): the IAM examples in `gcloud help` use `my-user@gmail.com`, an address on a real email domain rather than a reserved example domain, so running them unchanged `add-iam-policy-binding` would grant the role to the account if it exists and `remove-iam-policy-binding` would remove a matching existing binding, revoking the account's access; the examples here use `PRINCIPAL_EMAIL` for `my-user@gmail.com` (replace it with the principal you have approval to change).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` / `get-iam-policy` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `list` example omits `--bucket` and `--location`, which the SYNOPSIS requires (`gcloud logging views list --bucket=BUCKET --location=LOCATION`; gcloud 593.0.0: "argument --bucket --location: Must be specified"); the runnable form uses the same Adapted example as the help text above (`--bucket=BUCKET --location=LOCATION --project=PROJECT_ID`; replace them with your values).
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them); the examples that gave only the command add the SYNOPSIS placeholders (see the Corrected line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/logging/views (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
