---
source: https://docs.cloud.google.com/sdk/gcloud/reference/resource-manager/folders
---

# gcloud resource-manager folders

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud resource-manager folders add-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the project that gcloud uses for the request (`--project=PROJECT_ID`; quota and billing, not the target), use placeholders for principals on real email domains and use the `ROLE_ID` placeholder, also in their descriptions, for role IDs that are not in the IAM roles reference (Notes); the other email addresses and domains on real email domains use the reserved `example.com` domain; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud resource-manager folders add-iam-policy-binding - add IAM policy
        binding for a folder

SYNOPSIS
    gcloud resource-manager folders add-iam-policy-binding FOLDER
        --member=PRINCIPAL --role=ROLE
        [--condition=[KEY=VALUE,...] | --condition-from-file=PATH_TO_FILE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Adds a policy binding to the IAM policy of a folder, given a folder ID and
    the binding. One binding consists of a member, a role, and an optional
    condition.

EXAMPLES
    To add an IAM policy binding for the role of 'ROLE_ID' for the user
    'PRINCIPAL_EMAIL' on the folder 'folder-id', run:

        $ gcloud resource-manager folders add-iam-policy-binding folder-id \
            --member='user:PRINCIPAL_EMAIL' --role='ROLE_ID' \
            --project=PROJECT_ID

    To add an IAM policy binding which expires at the end of the year 2018 for
    the role of 'roles/storage.objectAdmin' and the user 'PRINCIPAL_EMAIL'
    on the folder 'folder-id', run:

        $ gcloud resource-manager folders add-iam-policy-binding folder-id \
            --member='user:PRINCIPAL_EMAIL' \
            --role='roles/storage.objectAdmin' \
            --condition='expression=request.time <
         timestamp("2019-01-01T00:00:00Z"),title=expires_end_of_2018,description=Expires at midnight on 2018-12-31' \
            --project=PROJECT_ID

    See https://cloud.google.com/iam/docs/managing-policies for details of
    policy role and member types.

POSITIONAL ARGUMENTS
     Folder resource - The ID of the folder to add the IAM binding. This
     represents a Cloud resource.

     This must be specified.

       FOLDER
          ID of the folder or fully qualified identifier for the folder.

          To set the folder attribute:
          + provide the argument folder on the command line.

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

OPTIONAL FLAGS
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

API REFERENCE
    This command uses the cloudresourcemanager/v2 API. The full documentation
    for this API can be found at: https://cloud.google.com/resource-manager

NOTES
    These variants are also available:

        $ gcloud alpha resource-manager folders add-iam-policy-binding

        $ gcloud beta resource-manager folders add-iam-policy-binding
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud resource-manager folders add-iam-policy-binding folder-id \
    --member='user:PRINCIPAL_EMAIL' \
    --role='roles/storage.objectAdmin' \
    --condition='expression=request.time < timestamp("2019-01-01T00:00:00Z"),title=expires_end_of_2018,description=Expires at midnight on 2018-12-31' \
    --project=PROJECT_ID
```

### gcloud resource-manager folders create

Adapted (not in the official docs): in this help text, the `create` example names the existing resources with placeholders (`FOLDER_ID`, `ORGANIZATION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud resource-manager folders create - create a new folder

SYNOPSIS
    gcloud resource-manager folders create --display-name=DISPLAY_NAME
        [--async] [--folder=FOLDER_ID] [--organization=ORGANIZATION_ID]
        [--tags=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Creates a new folder in the given parent folder or organization.

EXAMPLES
    The following command creates a folder with the name abc into a folder with
    the ID FOLDER_ID:

        $ gcloud resource-manager folders create --display-name=abc \
            --folder=FOLDER_ID

    The following command creates a folder with the name abc into an
    organization with ID ORGANIZATION_ID:

        $ gcloud resource-manager folders create --display-name=abc \
            --organization=ORGANIZATION_ID

REQUIRED FLAGS
     --display-name=DISPLAY_NAME
        Friendly display name to use for the new folder.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --folder=FOLDER_ID
        ID for the folder to use as a parent

     --organization=ORGANIZATION_ID
        ID for the organization to use as a parent

     --tags=[KEY=VALUE,...]
        List of tags KEY=VALUE pairs to bind. Each item must be expressed as
        <tag-key-namespaced-name>=<tag-value-short-name>.

        Example: 123/environment=production,123/costCenter=marketing

        Note: Currently this field is in Preview.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha resource-manager folders create

        $ gcloud beta resource-manager folders create
```

### gcloud resource-manager folders delete

Adapted (not in the official docs): in this help text, the `delete` example adds `--project=PROJECT_ID` as the project that gcloud uses for the request (quota and billing; it does not select the target) and the existing resources with placeholders (`FOLDER_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud resource-manager folders delete - delete a folder

SYNOPSIS
    gcloud resource-manager folders delete FOLDER_ID [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a folder, given a valid folder ID.

    This command can fail for the following reasons:
      o There is no folder with the given ID.
      o The active account does not have permission to delete the given
        folder.
      o The folder to be deleted is not empty.

EXAMPLES
    The following command deletes a folder with the ID FOLDER_ID:

        $ gcloud resource-manager folders delete FOLDER_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     FOLDER_ID
        ID for the folder you want to delete.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha resource-manager folders delete

        $ gcloud beta resource-manager folders delete
```

### gcloud resource-manager folders describe

Adapted (not in the official docs): in this help text, the `describe` example adds `--project=PROJECT_ID` as the project that gcloud uses for the request (quota and billing; it does not select the target) and the existing resources with placeholders (`FOLDER_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud resource-manager folders describe - show metadata for a folder

SYNOPSIS
    gcloud resource-manager folders describe FOLDER_ID [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Shows metadata for a folder, given a valid folder ID.

    This command can fail for the following reasons:
      o The folder specified does not exist.
      o The active account does not have permission to access the given
        folder.

EXAMPLES
    The following command prints metadata for a folder with the ID FOLDER_ID:

        $ gcloud resource-manager folders describe FOLDER_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     FOLDER_ID
        ID for the folder you want to describe.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha resource-manager folders describe

        $ gcloud beta resource-manager folders describe
```

### gcloud resource-manager folders get-ancestors-iam-policy

```text
NAME
    gcloud resource-manager folders get-ancestors-iam-policy - get IAM policies
        for a folder and its ancestors

SYNOPSIS
    gcloud resource-manager folders get-ancestors-iam-policy FOLDER_ID
        [--include-deny] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get IAM policies for a folder and its ancestors, given a folder ID.

EXAMPLES
    To get IAM policies for folder 3589215982 and its ancestors, run:

        $ gcloud resource-manager folders get-ancestors-iam-policy 3589215982

POSITIONAL ARGUMENTS
     Folder resource - ID for the folder you want to get IAM policy for. This
     represents a Cloud resource.

     This must be specified.

       FOLDER_ID
          ID of the folder or fully qualified identifier for the folder.

          To set the folder attribute:
          + provide the argument folder_id on the command line.

FLAGS
     --include-deny
        Include deny policies on the project and its ancestors in the result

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

NOTES
    These variants are also available:

        $ gcloud alpha resource-manager folders get-ancestors-iam-policy

        $ gcloud beta resource-manager folders get-ancestors-iam-policy
```

### gcloud resource-manager folders get-iam-policy

Adapted (not in the official docs): in this help text, the IAM policy examples name the project that gcloud uses for the request (`--project=PROJECT_ID`; quota and billing, not the target); the `get-iam-policy` example adds `--project=PROJECT_ID` as the project that gcloud uses for the request (quota and billing; it does not select the target) and the existing resources with placeholders (`FOLDER_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud resource-manager folders get-iam-policy - get IAM policy for a
        folder

SYNOPSIS
    gcloud resource-manager folders get-iam-policy FOLDER_ID
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Gets the IAM policy for a folder, given a folder ID.

EXAMPLES
    The following command prints the IAM policy for a folder with the ID
    FOLDER_ID:

        $ gcloud resource-manager folders get-iam-policy FOLDER_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     FOLDER_ID
        ID for the folder whose policy you want to get.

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

NOTES
    These variants are also available:

        $ gcloud alpha resource-manager folders get-iam-policy

        $ gcloud beta resource-manager folders get-iam-policy
```

### gcloud resource-manager folders list

```text
NAME
    gcloud resource-manager folders list - list folders accessible by the
        active account

SYNOPSIS
    gcloud resource-manager folders list [--folder=FOLDER_ID]
        [--organization=ORGANIZATION_ID] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all folders to which the user has access under the specified parent
    (either an Organization or a Folder). Exactly one of --folder or
    --organization must be provided.

EXAMPLES
    The following command lists folders under org with ID 123456789:

        $ gcloud resource-manager folders list --organization=123456789

    The following command lists folders under folder with ID 123456789:

        $ gcloud resource-manager folders list --folder=123456789

FLAGS
     --folder=FOLDER_ID
        ID for the folder to list folders under

     --organization=ORGANIZATION_ID
        ID for the organization to list folders under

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

        $ gcloud alpha resource-manager folders list

        $ gcloud beta resource-manager folders list
```

### gcloud resource-manager folders move

Adapted (not in the official docs): in this help text, the `move` example names the existing resources with placeholders (`FOLDER_ID` for the folder to move, `DESTINATION_FOLDER_ID` for the new parent folder, `ORGANIZATION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud resource-manager folders move - move a folder to a new position
        within the same organization

SYNOPSIS
    gcloud resource-manager folders move FOLDER_ID [--async]
        [--folder=FOLDER_ID] [--organization=ORGANIZATION_ID]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Move the given folder under a new parent folder or under the organization.
    Exactly one of --folder or --organization must be provided.

    This command can fail for the following reasons:
      o There is no folder with the given ID.
      o There is no parent with the given type and ID.
      o The new parent is not in the same organization of the given folder.
      o Permission missing for performing this move.

EXAMPLES
    The following command moves a folder with the ID FOLDER_ID into a folder
    with the ID DESTINATION_FOLDER_ID:

        $ gcloud resource-manager folders move FOLDER_ID --folder=DESTINATION_FOLDER_ID

    The following command moves a folder with the ID FOLDER_ID into an
    organization with ID ORGANIZATION_ID:

        $ gcloud resource-manager folders move FOLDER_ID --organization=ORGANIZATION_ID

POSITIONAL ARGUMENTS
     FOLDER_ID
        ID for the folder you want to move.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --folder=FOLDER_ID
        ID for the folder to use as a parent

     --organization=ORGANIZATION_ID
        ID for the organization to use as a parent

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha resource-manager folders move

        $ gcloud beta resource-manager folders move
```

### gcloud resource-manager folders remove-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the project that gcloud uses for the request (`--project=PROJECT_ID`; quota and billing, not the target), use placeholders for principals on real email domains and use the `ROLE_ID` placeholder, also in their descriptions, for role IDs that are not in the IAM roles reference (Notes); the other email addresses and domains on real email domains use the reserved `example.com` domain; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud resource-manager folders remove-iam-policy-binding - remove IAM
        policy binding for a folder

SYNOPSIS
    gcloud resource-manager folders remove-iam-policy-binding FOLDER
        --member=PRINCIPAL --role=ROLE
        [--all | --condition=[KEY=VALUE,...]
          | --condition-from-file=PATH_TO_FILE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Removes a policy binding to the IAM policy of a folder, given a folder ID
    and the binding. One binding consists of a member, a role, and an optional
    condition.

EXAMPLES
    To remove an IAM policy binding for the role of 'ROLE_ID' for the user
    'PRINCIPAL_EMAIL' on the folder 'folder-id', run:

        $ gcloud resource-manager folders remove-iam-policy-binding \
            folder-id --member='user:PRINCIPAL_EMAIL' \
            --role='ROLE_ID' \
            --project=PROJECT_ID

    To remove an IAM policy binding with a condition of
    expression='request.time < timestamp("2019-01-01T00:00:00Z")',
    title='expires_end_of_2018', and description='Expires at midnight on
    2018-12-31' for the role of 'roles/storage.objectAdmin' for the user
    'PRINCIPAL_EMAIL' on the folder 'folder-id', run:

        $ gcloud resource-manager folders remove-iam-policy-binding \
            folder-id --member='user:PRINCIPAL_EMAIL' \
            --role='roles/storage.objectAdmin' \
            --condition='expression=request.time <
         timestamp("2019-01-01T00:00:00Z"),title=expires_end_of_2018,description=Expires at midnight on 2018-12-31' \
            --project=PROJECT_ID

    To remove all IAM policy bindings regardless of the condition for the role
    of 'roles/storage.objectAdmin' and for the user 'PRINCIPAL_EMAIL' on
    the folder 'folder-id', run:

        $ gcloud resource-manager folders remove-iam-policy-binding \
            folder-id --member='user:PRINCIPAL_EMAIL' \
            --role='roles/storage.objectAdmin' --all \
            --project=PROJECT_ID

    See https://cloud.google.com/iam/docs/managing-policies for details of
    policy role and member types.

POSITIONAL ARGUMENTS
     Folder resource - The ID of the folder to remove the IAM binding. This
     represents a Cloud resource.

     This must be specified.

       FOLDER
          ID of the folder or fully qualified identifier for the folder.

          To set the folder attribute:
          + provide the argument folder on the command line.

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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the cloudresourcemanager/v2 API. The full documentation
    for this API can be found at: https://cloud.google.com/resource-manager

NOTES
    These variants are also available:

        $ gcloud alpha resource-manager folders remove-iam-policy-binding

        $ gcloud beta resource-manager folders remove-iam-policy-binding
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud resource-manager folders remove-iam-policy-binding folder-id \
    --member='user:PRINCIPAL_EMAIL' \
    --role='roles/storage.objectAdmin' \
    --condition='expression=request.time < timestamp("2019-01-01T00:00:00Z"),title=expires_end_of_2018,description=Expires at midnight on 2018-12-31' \
    --project=PROJECT_ID
```

### gcloud resource-manager folders set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud resource-manager folders set-iam-policy - set IAM policy for a
        folder

SYNOPSIS
    gcloud resource-manager folders set-iam-policy FOLDER_ID POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Sets the IAM policy for a folder, given a folder ID and a file encoded in
    JSON or YAML that contains the IAM policy.

POSITIONAL ARGUMENTS
     FOLDER_ID
        ID for the folder whose policy you want to set.

     POLICY_FILE
        JSON or YAML file with the IAM policy.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha resource-manager folders set-iam-policy

        $ gcloud beta resource-manager folders set-iam-policy
```

Adapted (not in the official docs): read-only example in place of the removed `set-iam-policy` example; it shows the current IAM policy of the same resource and changes nothing (see Notes).

```bash
gcloud resource-manager folders get-iam-policy FOLDER_ID \
    --project=PROJECT_ID
```

### gcloud resource-manager folders undelete

Adapted (not in the official docs): in this help text, the `undelete` example adds `--project=PROJECT_ID` as the project that gcloud uses for the request (quota and billing; it does not select the target) and the existing resources with placeholders (`FOLDER_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud resource-manager folders undelete - undelete a folder

SYNOPSIS
    gcloud resource-manager folders undelete FOLDER_ID [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Undeletes the folder with the given folder ID.

    This command can fail for the following reasons:
      o There is no folder with the given ID.
      o The active account does not have Owner or Editor permissions for the
        given folder.
      o When the folder to be undeleted has the same display name as an
        active folder under this folder's parent.

EXAMPLES
    The following command undeletes the folder with the ID FOLDER_ID:

        $ gcloud resource-manager folders undelete FOLDER_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     FOLDER_ID
        ID for the folder you want to undelete.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha resource-manager folders undelete

        $ gcloud beta resource-manager folders undelete
```

### gcloud resource-manager folders update

Adapted (not in the official docs): in this help text, the `update` example adds `--project=PROJECT_ID` as the project that gcloud uses for the request (quota and billing; it does not select the target) and the existing resources with placeholders (`FOLDER_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud resource-manager folders update - update the display name of a
        folder

SYNOPSIS
    gcloud resource-manager folders update FOLDER_ID
        --display-name=DISPLAY_NAME [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Updates the given folder with new folder name.

    This command can fail for the following reasons:
      o There is no folder with the given ID.
      o The active account does not have permission to update the given
        folder.
      o The new display name is taken by another folder under this folder's
        parent.

EXAMPLES
    The following command updates a folder with the ID FOLDER_ID to have the
    name "Foo Bar and Grill":

        $ gcloud resource-manager folders update FOLDER_ID \
            --display-name="Foo Bar and Grill" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     FOLDER_ID
        ID for the folder you want to update.

REQUIRED FLAGS
     --display-name=DISPLAY_NAME
        New display name for the folder (unique under the same parent).

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha resource-manager folders update

        $ gcloud beta resource-manager folders update
```

### gcloud beta resource-manager folders add-iam-policy-binding

```text
NAME
    gcloud beta resource-manager folders add-iam-policy-binding - add IAM
        policy binding for a folder

SYNOPSIS
    gcloud beta resource-manager folders add-iam-policy-binding FOLDER
        --member=PRINCIPAL --role=ROLE
        [--condition=[KEY=VALUE,...] | --condition-from-file=PATH_TO_FILE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta resource-manager folders create

```text
NAME
    gcloud beta resource-manager folders create - create a new folder

SYNOPSIS
    gcloud beta resource-manager folders create --display-name=DISPLAY_NAME
        [--async] [--folder=FOLDER_ID] [--organization=ORGANIZATION_ID]
        [--tags=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta resource-manager folders delete

```text
NAME
    gcloud beta resource-manager folders delete - delete a folder

SYNOPSIS
    gcloud beta resource-manager folders delete FOLDER_ID
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta resource-manager folders describe

```text
NAME
    gcloud beta resource-manager folders describe - show metadata for a folder

SYNOPSIS
    gcloud beta resource-manager folders describe FOLDER_ID
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta resource-manager folders get-ancestors-iam-policy

```text
NAME
    gcloud beta resource-manager folders get-ancestors-iam-policy - get IAM
        policies for a folder and its ancestors

SYNOPSIS
    gcloud beta resource-manager folders get-ancestors-iam-policy FOLDER_ID
        [--include-deny] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta resource-manager folders get-iam-policy

```text
NAME
    gcloud beta resource-manager folders get-iam-policy - get IAM policy for a
        folder

SYNOPSIS
    gcloud beta resource-manager folders get-iam-policy FOLDER_ID
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta resource-manager folders list

```text
NAME
    gcloud beta resource-manager folders list - list folders accessible by the
        active account

SYNOPSIS
    gcloud beta resource-manager folders list [--folder=FOLDER_ID]
        [--organization=ORGANIZATION_ID] [--show-deleted] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta resource-manager folders move

```text
NAME
    gcloud beta resource-manager folders move - move a folder to a new position
        within the same organization

SYNOPSIS
    gcloud beta resource-manager folders move FOLDER_ID [--async]
        [--folder=FOLDER_ID] [--organization=ORGANIZATION_ID]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta resource-manager folders remove-iam-policy-binding

```text
NAME
    gcloud beta resource-manager folders remove-iam-policy-binding - remove IAM
        policy binding for a folder

SYNOPSIS
    gcloud beta resource-manager folders remove-iam-policy-binding FOLDER
        --member=PRINCIPAL --role=ROLE
        [--all | --condition=[KEY=VALUE,...]
          | --condition-from-file=PATH_TO_FILE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta resource-manager folders set-iam-policy

```text
NAME
    gcloud beta resource-manager folders set-iam-policy - set IAM policy for a
        folder

SYNOPSIS
    gcloud beta resource-manager folders set-iam-policy FOLDER_ID POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta resource-manager folders undelete

```text
NAME
    gcloud beta resource-manager folders undelete - undelete a folder

SYNOPSIS
    gcloud beta resource-manager folders undelete FOLDER_ID
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta resource-manager folders update

```text
NAME
    gcloud beta resource-manager folders update - update the display name of a
        folder

SYNOPSIS
    gcloud beta resource-manager folders update FOLDER_ID
        --display-name=DISPLAY_NAME [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha resource-manager folders add-iam-policy-binding

```text
NAME
    gcloud alpha resource-manager folders add-iam-policy-binding - add IAM
        policy binding for a folder

SYNOPSIS
    gcloud alpha resource-manager folders add-iam-policy-binding FOLDER
        --member=PRINCIPAL --role=ROLE
        [--condition=[KEY=VALUE,...] | --condition-from-file=PATH_TO_FILE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha resource-manager folders create

```text
NAME
    gcloud alpha resource-manager folders create - create a new folder

SYNOPSIS
    gcloud alpha resource-manager folders create --display-name=DISPLAY_NAME
        [--async] [--folder=FOLDER_ID] [--organization=ORGANIZATION_ID]
        [--tags=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha resource-manager folders delete

```text
NAME
    gcloud alpha resource-manager folders delete - delete a folder

SYNOPSIS
    gcloud alpha resource-manager folders delete FOLDER_ID
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha resource-manager folders describe

```text
NAME
    gcloud alpha resource-manager folders describe - show metadata for a folder

SYNOPSIS
    gcloud alpha resource-manager folders describe FOLDER_ID
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha resource-manager folders get-ancestors-iam-policy

```text
NAME
    gcloud alpha resource-manager folders get-ancestors-iam-policy - get IAM
        policies for a folder and its ancestors

SYNOPSIS
    gcloud alpha resource-manager folders get-ancestors-iam-policy FOLDER_ID
        [--include-deny] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha resource-manager folders get-iam-policy

```text
NAME
    gcloud alpha resource-manager folders get-iam-policy - get the IAM policy
        for a folder

SYNOPSIS
    gcloud alpha resource-manager folders get-iam-policy FOLDER
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha resource-manager folders list

```text
NAME
    gcloud alpha resource-manager folders list - list folders accessible by the
        active account

SYNOPSIS
    gcloud alpha resource-manager folders list [--folder=FOLDER_ID]
        [--organization=ORGANIZATION_ID] [--show-deleted] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha resource-manager folders move

```text
NAME
    gcloud alpha resource-manager folders move - move a folder to a new
        position within the same organization

SYNOPSIS
    gcloud alpha resource-manager folders move FOLDER_ID [--async]
        [--folder=FOLDER_ID] [--organization=ORGANIZATION_ID]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha resource-manager folders remove-iam-policy-binding

```text
NAME
    gcloud alpha resource-manager folders remove-iam-policy-binding - remove
        IAM policy binding for a folder

SYNOPSIS
    gcloud alpha resource-manager folders remove-iam-policy-binding FOLDER
        --member=PRINCIPAL --role=ROLE
        [--all | --condition=[KEY=VALUE,...]
          | --condition-from-file=PATH_TO_FILE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha resource-manager folders search

```text
NAME
    gcloud alpha resource-manager folders search - search folders matching the
        specified query

SYNOPSIS
    gcloud alpha resource-manager folders search [--query=QUERY]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command lists the folders that have been marked for deletion:

        $ gcloud alpha resource-manager folders search \
            --query='state:DELETE_REQUESTED'

    Folders with their displayNames starting with sun like sunflower-folder,
    sunburn-folder etc. can be listed using the below command

        $ gcloud alpha resource-manager folders search \
            --query='displayName:sun*'
```

### gcloud alpha resource-manager folders set-iam-policy

```text
NAME
    gcloud alpha resource-manager folders set-iam-policy - set IAM policy for a
        folder

SYNOPSIS
    gcloud alpha resource-manager folders set-iam-policy FOLDER_ID POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha resource-manager folders undelete

```text
NAME
    gcloud alpha resource-manager folders undelete - undelete a folder

SYNOPSIS
    gcloud alpha resource-manager folders undelete FOLDER_ID
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha resource-manager folders update

```text
NAME
    gcloud alpha resource-manager folders update - update the display name of a
        folder

SYNOPSIS
    gcloud alpha resource-manager folders update FOLDER_ID
        --display-name=DISPLAY_NAME [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud resource-manager folders add-iam-policy-binding` | `FOLDER` | POSITIONAL ARGUMENTS | ID of the folder or fully qualified identifier for the folder. |
| `gcloud resource-manager folders add-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to add the binding for. |
| `gcloud resource-manager folders add-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | Role name to assign to the principal. |
| `gcloud resource-manager folders add-iam-policy-binding` | `--condition=[KEY=VALUE,...]` | OPTIONAL FLAGS | A condition to include in the binding. |
| `gcloud resource-manager folders add-iam-policy-binding` | `--condition-from-file=PATH_TO_FILE` | OPTIONAL FLAGS | Path to a local JSON or YAML file that defines the condition. |
| `gcloud resource-manager folders create` | `--display-name=DISPLAY_NAME` | REQUIRED FLAGS | Friendly display name to use for the new folder. |
| `gcloud resource-manager folders create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud resource-manager folders create` | `--folder=FOLDER_ID` | OPTIONAL FLAGS | ID for the folder to use as a parent |
| `gcloud resource-manager folders create` | `--organization=ORGANIZATION_ID` | OPTIONAL FLAGS | ID for the organization to use as a parent |
| `gcloud resource-manager folders create` | `--tags=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of tags KEY=VALUE pairs to bind. |
| `gcloud resource-manager folders delete` | `FOLDER_ID` | POSITIONAL ARGUMENTS | ID for the folder you want to delete. |
| `gcloud resource-manager folders describe` | `FOLDER_ID` | POSITIONAL ARGUMENTS | ID for the folder you want to describe. |
| `gcloud resource-manager folders get-ancestors-iam-policy` | `FOLDER_ID` | POSITIONAL ARGUMENTS | ID of the folder or fully qualified identifier for the folder. |
| `gcloud resource-manager folders get-ancestors-iam-policy` | `--include-deny` | FLAGS | Include deny policies on the project and its ancestors in the result |
| `gcloud resource-manager folders get-ancestors-iam-policy` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud resource-manager folders get-ancestors-iam-policy` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud resource-manager folders get-ancestors-iam-policy` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud resource-manager folders get-ancestors-iam-policy` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud resource-manager folders get-iam-policy` | `FOLDER_ID` | POSITIONAL ARGUMENTS | ID for the folder whose policy you want to get. |
| `gcloud resource-manager folders get-iam-policy` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud resource-manager folders get-iam-policy` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud resource-manager folders get-iam-policy` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud resource-manager folders get-iam-policy` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud resource-manager folders list` | `--folder=FOLDER_ID` | FLAGS | ID for the folder to list folders under |
| `gcloud resource-manager folders list` | `--organization=ORGANIZATION_ID` | FLAGS | ID for the organization to list folders under |
| `gcloud resource-manager folders list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud resource-manager folders list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud resource-manager folders list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud resource-manager folders list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud resource-manager folders list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud resource-manager folders move` | `FOLDER_ID` | POSITIONAL ARGUMENTS | ID for the folder you want to move. |
| `gcloud resource-manager folders move` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud resource-manager folders move` | `--folder=FOLDER_ID` | FLAGS | ID for the folder to use as a parent |
| `gcloud resource-manager folders move` | `--organization=ORGANIZATION_ID` | FLAGS | ID for the organization to use as a parent |
| `gcloud resource-manager folders remove-iam-policy-binding` | `FOLDER` | POSITIONAL ARGUMENTS | ID of the folder or fully qualified identifier for the folder. |
| `gcloud resource-manager folders remove-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to remove the binding for. |
| `gcloud resource-manager folders remove-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | The role to remove the principal from. |
| `gcloud resource-manager folders remove-iam-policy-binding` | `--all` | OPTIONAL FLAGS | Remove all bindings with this role and principal, irrespective of any conditions. |
| `gcloud resource-manager folders remove-iam-policy-binding` | `--condition=[KEY=VALUE,...]` | OPTIONAL FLAGS | The condition of the binding that you want to remove. |
| `gcloud resource-manager folders remove-iam-policy-binding` | `--condition-from-file=PATH_TO_FILE` | OPTIONAL FLAGS | Path to a local JSON or YAML file that defines the condition. |
| `gcloud resource-manager folders set-iam-policy` | `FOLDER_ID` | POSITIONAL ARGUMENTS | ID for the folder whose policy you want to set. |
| `gcloud resource-manager folders set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | JSON or YAML file with the IAM policy. |
| `gcloud resource-manager folders undelete` | `FOLDER_ID` | POSITIONAL ARGUMENTS | ID for the folder you want to undelete. |
| `gcloud resource-manager folders update` | `FOLDER_ID` | POSITIONAL ARGUMENTS | ID for the folder you want to update. |
| `gcloud resource-manager folders update` | `--display-name=DISPLAY_NAME` | REQUIRED FLAGS | New display name for the folder (unique under the same parent). |
| `gcloud alpha resource-manager folders search` | `--query=QUERY` | FLAGS | A boolean expression for the search criteria used to select the folders to return. |
| `gcloud alpha resource-manager folders search` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha resource-manager folders search` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | This flag specifies the maximum number of folders per page. |
| `gcloud alpha resource-manager folders search` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (IAM policy examples): the `add-iam-policy-binding` / `remove-iam-policy-binding` examples in `gcloud help` pass a short resource ID without `--project`, the examples here add `--project=PROJECT_ID` (replace it with your project). These resources are identified by their own ID (a numeric folder or organization ID, `tagKeys/...`, `tagValues/...` or a full resource name), so `--project` does not select the target: it sets only the project that gcloud uses for the request (quota and billing). Check the target resource by its ID before changing the binding.
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.
- Role ID: `gcloud help` writes `roles/editor` in the example and its description, but it is not listed in the IAM roles reference pages of the gcp-* skills (generated from the roles-permissions pages retrieved 2026-11-14), so this page uses the `ROLE_ID` placeholder in both (Adapted); replace it with the ID of the role to grant or to remove.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` / `undelete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property; the examples here use `--project=PROJECT_ID` (replace it with your project). These resources are identified by their own ID (a numeric folder or organization ID, `tagKeys/...`, `tagValues/...` or a full resource name), so `--project` does not select the target: it sets only the project that gcloud uses for the request (quota and billing). Replace the resource IDs in the example with your values, and check the target first by its ID and parent with the `describe` command of the same group where it exists. Existing resources that the examples name with fixed numeric IDs (such as `123`) are written as placeholders (`FOLDER_ID`, `ORGANIZATION_ID`), also in their descriptions; the IDs in read-only examples (such as `list`) and in flag descriptions are kept as the help gives them.
- Corrected from the official docs (IAM policy examples): the `get-iam-policy` examples in `gcloud help` pass a short resource ID without `--project`, the examples here add `--project=PROJECT_ID` (replace it with your project). These resources are identified by their own ID (a numeric folder or organization ID, `tagKeys/...`, `tagValues/...` or a full resource name), so `--project` does not select the target: it sets only the project that gcloud uses for the request (quota and billing).
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `test-user@gmail.com`, `test123@example.domain.com`, `domain:example.domain.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `test-user@example.com` for `test-user@gmail.com`, `SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com` for `test123@example.domain.com`, `domain:example.com` for `domain:example.domain.com`.
- Corrected from the official docs (IAM policy examples): the IAM examples in `gcloud help` use `test-user@gmail.com`, an address on a real email domain rather than a reserved example domain, so running them unchanged `add-iam-policy-binding` would grant the role to the account if it exists and `remove-iam-policy-binding` would remove a matching existing binding, revoking the account's access; the examples here use `PRINCIPAL_EMAIL` for `test-user@gmail.com` (replace it with the principal you have approval to change).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` / `get-iam-policy` examples here use `--project=PROJECT_ID` (resource IDs are written as placeholders only where the Adapted line of the example says so; otherwise they are kept as the help gives them), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same resource ID (and, where the command takes one, location) as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01).
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/resource-manager/folders (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
