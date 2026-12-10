---
source: https://docs.cloud.google.com/sdk/gcloud/reference/access-context-manager/policies
---

# gcloud access-context-manager policies

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud access-context-manager policies add-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`) and use placeholders for principals on real email domains; the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud access-context-manager policies add-iam-policy-binding - add IAM
        policy binding for an access policy

SYNOPSIS
    gcloud access-context-manager policies add-iam-policy-binding [POLICY]
        --member=PRINCIPAL --role=ROLE
        [--condition=[KEY=VALUE,...] | --condition-from-file=PATH_TO_FILE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Adds a policy binding to the IAM policy of an access policy. The binding
    consists of a role, identity, and access policy.

EXAMPLES
    To add an IAM policy binding for the role of roles/notebooks.admin for the
    user 'PRINCIPAL_EMAIL' on the access policy 'accessPolicies/123', run:

        $ gcloud access-context-manager policies add-iam-policy-binding \
            --member='user:PRINCIPAL_EMAIL' \
            --role='roles/notebooks.admin' accessPolicies/123 \
            --project=PROJECT_ID

    See https://cloud.google.com/iam/docs/managing-policies for details of
    policy role and member types.

POSITIONAL ARGUMENTS
     Policy resource - The access policy to add the IAM binding. This
     represents a Cloud resource.

     [POLICY]
        ID of the policy or fully qualified identifier for the policy.

        To set the policy attribute:
        * provide the argument policy on the command line;
        * set the property access_context_manager/policy;
        * automatically, if the current account belongs to an organization
          with exactly one access policy..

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
    This command uses the accesscontextmanager/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/access-context-manager/docs/reference/rest/

NOTES
    These variants are also available:

        $ gcloud alpha access-context-manager policies add-iam-policy-binding

        $ gcloud beta access-context-manager policies add-iam-policy-binding
```

### gcloud access-context-manager policies create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud access-context-manager policies create - create a new access policy

SYNOPSIS
    gcloud access-context-manager policies create --organization=ORGANIZATION
        --title=TITLE [--async] [--scopes=[SCOPES,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new Access Context Manager policy. An Access Context Manager
    policy, also known as an access policy, is a container for access levels
    and VPC Service Controls service perimeters.

    You can optionally specify either a folder or a project as a scope of an
    access policy. A scoped policy only allows projects under that scope to be
    restricted by any service perimeters defined with that policy. The scope
    must be within the organization that this policy is associated with. You
    can specify only one folder or project as the scope for an access policy.
    If you don't specify a scope, then the scope extends to the entire
    organization and any projects within the organization can be added to
    service perimeters in this policy.

    This command only creates an access policy. Access levels and service
    perimeters need to be created explicitly.

EXAMPLES
    To create an access policy that applies to the entire organization, run:

        $ gcloud access-context-manager policies create \
            --organization=organizations/123 --title="My Policy" \
            --project=PROJECT_ID

    To create an access policy that applies to the folder with the ID 345, run:

        $ gcloud access-context-manager policies create \
            --organization=organizations/123 --scopes=folders/345 \
            --title="My Folder Policy" \
            --project=PROJECT_ID

    Only projects within this folder can be added to service perimeters within
    this policy.

    To create an access policy that applies only to the project with the
    project number 567, run:

        $ gcloud access-context-manager policies create \
            --organization=organizations/123 --scopes=projects/567 \
            --title="My Project Policy" \
            --project=PROJECT_ID

REQUIRED FLAGS
     --organization=ORGANIZATION
        Parent organization for the access policies.

     --title=TITLE
        Short human-readable title of the access policy.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --scopes=[SCOPES,...]
        Folder or project on which this policy is applicable. You can specify
        only one folder or project as the scope and the scope must exist within
        the specified organization. If you don't specify a scope, the policy
        applies to the entire organization.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the accesscontextmanager/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/access-context-manager/docs/reference/rest/

NOTES
    These variants are also available:

        $ gcloud alpha access-context-manager policies create

        $ gcloud beta access-context-manager policies create
```

### gcloud access-context-manager policies delete

```text
NAME
    gcloud access-context-manager policies delete - delete an access policy

SYNOPSIS
    gcloud access-context-manager policies delete [POLICY]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a given access policy.

POSITIONAL ARGUMENTS
     Policy resource - The access policy you want to delete. This represents a
     Cloud resource.

     [POLICY]
        ID of the policy or fully qualified identifier for the policy.

        To set the policy attribute:
        * provide the argument policy on the command line;
        * set the property access_context_manager/policy;
        * automatically, if the current account belongs to an organization
          with exactly one access policy..

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the accesscontextmanager/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/access-context-manager/docs/reference/rest/

NOTES
    These variants are also available:

        $ gcloud alpha access-context-manager policies delete

        $ gcloud beta access-context-manager policies delete
```

### gcloud access-context-manager policies describe

```text
NAME
    gcloud access-context-manager policies describe - show details about an
        access policy

SYNOPSIS
    gcloud access-context-manager policies describe [POLICY]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Show details about a given access policy.

POSITIONAL ARGUMENTS
     Policy resource - The access level you want to show details about. This
     represents a Cloud resource.

     [POLICY]
        ID of the policy or fully qualified identifier for the policy.

        To set the policy attribute:
        * provide the argument policy on the command line;
        * set the property access_context_manager/policy;
        * automatically, if the current account belongs to an organization
          with exactly one access policy..

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the accesscontextmanager/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/access-context-manager/docs/reference/rest/

NOTES
    These variants are also available:

        $ gcloud alpha access-context-manager policies describe

        $ gcloud beta access-context-manager policies describe
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud access-context-manager policies describe \
    --project=PROJECT_ID
```

### gcloud access-context-manager policies get-iam-policy

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud access-context-manager policies get-iam-policy - get the IAM policy
        for an access policy

SYNOPSIS
    gcloud access-context-manager policies get-iam-policy [POLICY]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud access-context-manager policies get-iam-policy Displays the IAM
    policy associated with an access policy. If formatted as JSON, the output
    can be edited and used as a policy file for set-iam-policy. The output
    includes an "etag" field identifying the version emitted and allowing
    detection of concurrent policy updates; see $ {parent} set-iam-policy for
    additional details.

EXAMPLES
    To print the IAM policy for a given access policy, run:

        $ gcloud access-context-manager policies get-iam-policy \
            accessPolicies/1234 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Policy resource - The access policy for which to display the IAM policy.
     This represents a Cloud resource.

     [POLICY]
        ID of the policy or fully qualified identifier for the policy.

        To set the policy attribute:
        * provide the argument policy on the command line;
        * set the property access_context_manager/policy;
        * automatically, if the current account belongs to an organization
          with exactly one access policy..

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
    This command uses the accesscontextmanager/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/access-context-manager/docs/reference/rest/

NOTES
    These variants are also available:

        $ gcloud alpha access-context-manager policies get-iam-policy

        $ gcloud beta access-context-manager policies get-iam-policy
```

### gcloud access-context-manager policies list

Adapted (not in the official docs): in this help text, the `gcloud access-context-manager policies list` example adds the arguments that the SYNOPSIS requires (`--organization=ORGANIZATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud access-context-manager policies list - list access policies

SYNOPSIS
    gcloud access-context-manager policies list --organization=ORGANIZATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List access policies.

EXAMPLES
    To list access policies, run the following command:

        $ gcloud access-context-manager policies list --organization=ORGANIZATION --project=PROJECT_ID

    This command prints a list of Access Policies in a tabular form:

        NAME      ORGANIZATION SCOPE        TITLE      ETAG
        MY_POLICY 12345        projects/123 My Policy  123abcdef

REQUIRED FLAGS
     Organization resource - The parent organization of the policies you want
     to list. This represents a Cloud resource.

     This must be specified.

       --organization=ORGANIZATION
          ID of the organization or fully qualified identifier for the
          organization.

          To set the organization attribute:
          + provide the argument --organization on the command line.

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
    This command uses the accesscontextmanager/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/access-context-manager/docs/reference/rest/

NOTES
    These variants are also available:

        $ gcloud alpha access-context-manager policies list

        $ gcloud beta access-context-manager policies list
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud access-context-manager policies list \
    --organization=organizations/123
```

### gcloud access-context-manager policies remove-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains and use the `ROLE_ID` placeholder, also in their descriptions, for role IDs that are not in the IAM roles reference (Notes); the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud access-context-manager policies remove-iam-policy-binding - remove
        IAM policy binding for an access policy

SYNOPSIS
    gcloud access-context-manager policies remove-iam-policy-binding [POLICY]
        --member=PRINCIPAL --role=ROLE
        [--all | --condition=[KEY=VALUE,...]
          | --condition-from-file=PATH_TO_FILE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Removes a policy binding to the IAM policy of an access policy, given an
    access policy ID and the binding.

EXAMPLES
    To remove an IAM policy binding for the role of ROLE_ID for the user
    'PRINCIPAL_EMAIL' on the access policy 'accessPolicies/123', run:

        $ gcloud access-context-manager policies remove-iam-policy-binding \
            accessPolicies/123 --member='user:PRINCIPAL_EMAIL' \
            --role='ROLE_ID' \
            --project=PROJECT_ID

    See https://cloud.google.com/iam/docs/managing-policies for details of
    policy role and member types.

POSITIONAL ARGUMENTS
     Policy resource - The access policy to remove the IAM binding. This
     represents a Cloud resource.

     [POLICY]
        ID of the policy or fully qualified identifier for the policy.

        To set the policy attribute:
        * provide the argument policy on the command line;
        * set the property access_context_manager/policy;
        * automatically, if the current account belongs to an organization
          with exactly one access policy..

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
    This command uses the accesscontextmanager/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/access-context-manager/docs/reference/rest/

NOTES
    These variants are also available:

        $ gcloud alpha access-context-manager policies \
            remove-iam-policy-binding

        $ gcloud beta access-context-manager policies \
            remove-iam-policy-binding
```

### gcloud access-context-manager policies set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud access-context-manager policies set-iam-policy - set IAM policy for
        an access policy

SYNOPSIS
    gcloud access-context-manager policies set-iam-policy [POLICY] POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Sets the IAM policy for a access policy, given access policy ID and a file
    encoded in JSON or YAML that contains the IAM policy.

EXAMPLES
    See https://cloud.google.com/iam/docs/managing-policies for details of the
    policy file format and contents.

POSITIONAL ARGUMENTS
     Policy resource - The access policy to set the IAM policy for. This
     represents a Cloud resource.

     [POLICY]
        ID of the policy or fully qualified identifier for the policy.

        To set the policy attribute:
        * provide the argument policy on the command line;
        * set the property access_context_manager/policy;
        * automatically, if the current account belongs to an organization
          with exactly one access policy..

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
    This command uses the accesscontextmanager/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/access-context-manager/docs/reference/rest/

NOTES
    These variants are also available:

        $ gcloud alpha access-context-manager policies set-iam-policy

        $ gcloud beta access-context-manager policies set-iam-policy
```

Adapted (not in the official docs): read-only example in place of the removed `set-iam-policy` example; it shows the current IAM policy of the same resource and changes nothing (see Notes).

```bash
gcloud access-context-manager policies get-iam-policy accessPolicies/1234 \
    --project=PROJECT_ID
```

### gcloud access-context-manager policies update

```text
NAME
    gcloud access-context-manager policies update - update an existing access
        policy

SYNOPSIS
    gcloud access-context-manager policies update [POLICY] [--title=TITLE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update an existing access policy.

POSITIONAL ARGUMENTS
     Policy resource - The access policy to update. This represents a Cloud
     resource.

     [POLICY]
        ID of the policy or fully qualified identifier for the policy.

        To set the policy attribute:
        * provide the argument policy on the command line;
        * set the property access_context_manager/policy.

FLAGS
     --title=TITLE
        Short human-readable title of the access policy.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha access-context-manager policies update

        $ gcloud beta access-context-manager policies update
```

### gcloud beta access-context-manager policies add-iam-policy-binding

```text
NAME
    gcloud beta access-context-manager policies add-iam-policy-binding - add
        IAM policy binding for an access policy

SYNOPSIS
    gcloud beta access-context-manager policies add-iam-policy-binding [POLICY]
        --member=PRINCIPAL --role=ROLE
        [--condition=[KEY=VALUE,...] | --condition-from-file=PATH_TO_FILE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta access-context-manager policies create

```text
NAME
    gcloud beta access-context-manager policies create - create a new access
        policy

SYNOPSIS
    gcloud beta access-context-manager policies create
        --organization=ORGANIZATION --title=TITLE [--async]
        [--scopes=[SCOPES,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta access-context-manager policies delete

```text
NAME
    gcloud beta access-context-manager policies delete - delete an access
        policy

SYNOPSIS
    gcloud beta access-context-manager policies delete [POLICY]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta access-context-manager policies describe

```text
NAME
    gcloud beta access-context-manager policies describe - show details about
        an access policy

SYNOPSIS
    gcloud beta access-context-manager policies describe [POLICY]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta access-context-manager policies get-iam-policy

```text
NAME
    gcloud beta access-context-manager policies get-iam-policy - get the IAM
        policy for an access policy

SYNOPSIS
    gcloud beta access-context-manager policies get-iam-policy [POLICY]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta access-context-manager policies list

```text
NAME
    gcloud beta access-context-manager policies list - list access policies

SYNOPSIS
    gcloud beta access-context-manager policies list
        --organization=ORGANIZATION [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta access-context-manager policies remove-iam-policy-binding

```text
NAME
    gcloud beta access-context-manager policies remove-iam-policy-binding -
        remove IAM policy binding for an access policy

SYNOPSIS
    gcloud beta access-context-manager policies remove-iam-policy-binding
        [POLICY] --member=PRINCIPAL --role=ROLE
        [--all | --condition=[KEY=VALUE,...]
          | --condition-from-file=PATH_TO_FILE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta access-context-manager policies set-iam-policy

```text
NAME
    gcloud beta access-context-manager policies set-iam-policy - set IAM policy
        for an access policy

SYNOPSIS
    gcloud beta access-context-manager policies set-iam-policy [POLICY]
        POLICY_FILE [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta access-context-manager policies update

```text
NAME
    gcloud beta access-context-manager policies update -

SYNOPSIS
    gcloud beta access-context-manager policies update [POLICY] [--title=TITLE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha access-context-manager policies add-iam-policy-binding

```text
NAME
    gcloud alpha access-context-manager policies add-iam-policy-binding - add
        IAM policy binding for an access policy

SYNOPSIS
    gcloud alpha access-context-manager policies add-iam-policy-binding
        [POLICY] --member=PRINCIPAL --role=ROLE
        [--condition=[KEY=VALUE,...] | --condition-from-file=PATH_TO_FILE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha access-context-manager policies config export

Adapted (not in the official docs): in this help text, the `export` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha access-context-manager policies config export - export the
        configuration for a Access Context Manager access policy

SYNOPSIS
    gcloud alpha access-context-manager policies config export ([POLICY] --all)
        [--path=PATH; default="-"] [--resource-format=RESOURCE_FORMAT]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To export the configuration for an access policy, run:

        $ gcloud alpha access-context-manager policies config export \
            my-access-policy \
            --project=PROJECT_ID

    To export the configuration for an access policy to a file, run:

        $ gcloud alpha access-context-manager policies config export \
            my-access-policy --path=/path/to/dir/ \
            --project=PROJECT_ID

    To export the configuration for an access policy in Terraform HCL format,
    run:

        $ gcloud alpha access-context-manager policies config export \
            my-access-policy --resource-format=terraform \
            --project=PROJECT_ID

    To export the configurations for all access policies within a project, run:

        $ gcloud alpha access-context-manager policies config export --all \
            --project=PROJECT_ID
```

### gcloud alpha access-context-manager policies create

```text
NAME
    gcloud alpha access-context-manager policies create - create a new access
        policy

SYNOPSIS
    gcloud alpha access-context-manager policies create
        --organization=ORGANIZATION --title=TITLE [--async]
        [--scopes=[SCOPES,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha access-context-manager policies delete

```text
NAME
    gcloud alpha access-context-manager policies delete - delete an access
        policy

SYNOPSIS
    gcloud alpha access-context-manager policies delete [POLICY]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha access-context-manager policies describe

```text
NAME
    gcloud alpha access-context-manager policies describe - show details about
        an access policy

SYNOPSIS
    gcloud alpha access-context-manager policies describe [POLICY]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha access-context-manager policies get-iam-policy

```text
NAME
    gcloud alpha access-context-manager policies get-iam-policy - get the IAM
        policy for an access policy

SYNOPSIS
    gcloud alpha access-context-manager policies get-iam-policy [POLICY]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha access-context-manager policies list

```text
NAME
    gcloud alpha access-context-manager policies list - list access policies

SYNOPSIS
    gcloud alpha access-context-manager policies list
        --organization=ORGANIZATION [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha access-context-manager policies remove-iam-policy-binding

```text
NAME
    gcloud alpha access-context-manager policies remove-iam-policy-binding -
        remove IAM policy binding for an access policy

SYNOPSIS
    gcloud alpha access-context-manager policies remove-iam-policy-binding
        [POLICY] --member=PRINCIPAL --role=ROLE
        [--all | --condition=[KEY=VALUE,...]
          | --condition-from-file=PATH_TO_FILE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha access-context-manager policies set-iam-policy

```text
NAME
    gcloud alpha access-context-manager policies set-iam-policy - set IAM
        policy for an access policy

SYNOPSIS
    gcloud alpha access-context-manager policies set-iam-policy [POLICY]
        POLICY_FILE [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha access-context-manager policies update

```text
NAME
    gcloud alpha access-context-manager policies update -

SYNOPSIS
    gcloud alpha access-context-manager policies update [POLICY]
        [--title=TITLE] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud access-context-manager policies add-iam-policy-binding` | `[POLICY]` | POSITIONAL ARGUMENTS | ID of the policy or fully qualified identifier for the policy. |
| `gcloud access-context-manager policies add-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to add the binding for. |
| `gcloud access-context-manager policies add-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | Role name to assign to the principal. |
| `gcloud access-context-manager policies add-iam-policy-binding` | `--condition=[KEY=VALUE,...]` | OPTIONAL FLAGS | A condition to include in the binding. |
| `gcloud access-context-manager policies add-iam-policy-binding` | `--condition-from-file=PATH_TO_FILE` | OPTIONAL FLAGS | Path to a local JSON or YAML file that defines the condition. |
| `gcloud access-context-manager policies create` | `--organization=ORGANIZATION` | REQUIRED FLAGS | Parent organization for the access policies. |
| `gcloud access-context-manager policies create` | `--title=TITLE` | REQUIRED FLAGS | Short human-readable title of the access policy. |
| `gcloud access-context-manager policies create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud access-context-manager policies create` | `--scopes=[SCOPES,...]` | OPTIONAL FLAGS | Folder or project on which this policy is applicable. |
| `gcloud access-context-manager policies delete` | `[POLICY]` | POSITIONAL ARGUMENTS | ID of the policy or fully qualified identifier for the policy. |
| `gcloud access-context-manager policies describe` | `[POLICY]` | POSITIONAL ARGUMENTS | ID of the policy or fully qualified identifier for the policy. |
| `gcloud access-context-manager policies get-iam-policy` | `[POLICY]` | POSITIONAL ARGUMENTS | ID of the policy or fully qualified identifier for the policy. |
| `gcloud access-context-manager policies get-iam-policy` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud access-context-manager policies get-iam-policy` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud access-context-manager policies get-iam-policy` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud access-context-manager policies get-iam-policy` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud access-context-manager policies list` | `--organization=ORGANIZATION` | REQUIRED FLAGS | ID of the organization or fully qualified identifier for the organization. |
| `gcloud access-context-manager policies list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud access-context-manager policies list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud access-context-manager policies list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud access-context-manager policies list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud access-context-manager policies remove-iam-policy-binding` | `[POLICY]` | POSITIONAL ARGUMENTS | ID of the policy or fully qualified identifier for the policy. |
| `gcloud access-context-manager policies remove-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to remove the binding for. |
| `gcloud access-context-manager policies remove-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | The role to remove the principal from. |
| `gcloud access-context-manager policies remove-iam-policy-binding` | `--all` | OPTIONAL FLAGS | Remove all bindings with this role and principal, irrespective of any conditions. |
| `gcloud access-context-manager policies remove-iam-policy-binding` | `--condition=[KEY=VALUE,...]` | OPTIONAL FLAGS | The condition of the binding that you want to remove. |
| `gcloud access-context-manager policies remove-iam-policy-binding` | `--condition-from-file=PATH_TO_FILE` | OPTIONAL FLAGS | Path to a local JSON or YAML file that defines the condition. |
| `gcloud access-context-manager policies set-iam-policy` | `[POLICY]` | POSITIONAL ARGUMENTS | ID of the policy or fully qualified identifier for the policy. |
| `gcloud access-context-manager policies set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |
| `gcloud access-context-manager policies update` | `[POLICY]` | POSITIONAL ARGUMENTS | ID of the policy or fully qualified identifier for the policy. |
| `gcloud access-context-manager policies update` | `--title=TITLE` | FLAGS | Short human-readable title of the access policy. |
| `gcloud alpha access-context-manager policies config export` | `[POLICY]` | POSITIONAL ARGUMENTS | ID of the policy or fully qualified identifier for the policy. |
| `gcloud alpha access-context-manager policies config export` | `--all` | POSITIONAL ARGUMENTS | Retrieve all resources within the project. |
| `gcloud alpha access-context-manager policies config export` | `--path=PATH` | FLAGS | Path of the directory or file to output configuration(s). Default: "-". |
| `gcloud alpha access-context-manager policies config export` | `--resource-format=RESOURCE_FORMAT` | FLAGS | Format of the configuration to export. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud access-context-manager policies describe` has no EXAMPLES in any release track on this page; this page adds a minimal example after its help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out.
- No example (not in the official docs): the help of `gcloud access-context-manager policies delete` has no EXAMPLES in any release track on this page, and its SYNOPSIS has no required argument that names the resource to change (the resource is given with optional flags), so this page adds no minimal example for it; see the SYNOPSIS and the flag descriptions above.
- No example (not in the official docs): the help of `gcloud access-context-manager policies update` has no EXAMPLES in any release track on this page, and its SYNOPSIS has no required argument that names the resource to change (the resource is given with optional flags), so this page adds no minimal example for it; see the SYNOPSIS and the flag descriptions above.
- Corrected from the official docs (IAM policy examples): the `add-iam-policy-binding` / `remove-iam-policy-binding` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and a same-named resource in another project could get the binding changed; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.
- Role ID: `gcloud help` writes `roles/editor` in the example and its description, but it is not listed in the IAM roles reference pages of the gcp-* skills (generated from the roles-permissions pages retrieved 2026-11-14), so this page uses the `ROLE_ID` placeholder in both (Adapted); replace it with the ID of the role to grant or to remove.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `export` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (IAM policy examples): the `get-iam-policy` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (examples that give only the command): the example of `gcloud access-context-manager policies list` (added: `--organization=ORGANIZATION`) in `gcloud help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `test-user@gmail.com`, `test123@example.domain.com`, `domain:example.domain.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `test-user@example.com` for `test-user@gmail.com`, `SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com` for `test123@example.domain.com`, `domain:example.com` for `domain:example.domain.com`.
- Corrected from the official docs (IAM policy examples): the IAM examples in `gcloud help` use `test-user@gmail.com`, an address on a real email domain rather than a reserved example domain, so running them unchanged `add-iam-policy-binding` would grant the role to the account if it exists and `remove-iam-policy-binding` would remove a matching existing binding, revoking the account's access; the examples here use `PRINCIPAL_EMAIL` for `test-user@gmail.com` (replace it with the principal you have approval to change).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `list` example omits `--organization`, which the SYNOPSIS requires (`gcloud access-context-manager policies list --organization=ORGANIZATION`; gcloud 593.0.0: "argument --organization: Must be specified."), so the runnable form adds `--organization=organizations/123`, the organization of the `create` examples on this page.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples and flag descriptions marked Adapted (see the Corrected and Removed lines above).
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them); the examples that gave only the command add the SYNOPSIS placeholders (see the Corrected line above). The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/access-context-manager/policies (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
