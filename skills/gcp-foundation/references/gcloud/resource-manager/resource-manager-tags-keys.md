---
source: https://docs.cloud.google.com/sdk/gcloud/reference/resource-manager/tags/keys
---

# gcloud resource-manager tags keys

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud resource-manager tags keys add-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the project that gcloud uses for the request (`--project=PROJECT_ID`; quota and billing, not the target), use placeholders for principals on real email domains and use the `ROLE_ID` placeholder, also in their descriptions, for role IDs that are not in the IAM roles reference (Notes); the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud resource-manager tags keys add-iam-policy-binding - adds a policy
        binding to the IAM policy of a TagKey

SYNOPSIS
    gcloud resource-manager tags keys add-iam-policy-binding RESOURCE_NAME
        --member=PRINCIPAL --role=ROLE
        [--condition=[KEY=VALUE,...] | --condition-from-file=PATH_TO_FILE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Adds the IAM policy binding for a TagKey resource given the binding and an
    identifier for the TagKey. The identifier can be the TagKey's parent/short
    name or the TagKey's ID in the form: tagKeys/{numeric_id}.

EXAMPLES
    To add an IAM policy binding for the role of 'ROLE_ID' for the user
    'PRINCIPAL_EMAIL' on the Tag Key 'tagKeys/123', run:

        $ gcloud resource-manager tags keys add-iam-policy-binding \
            tagKeys/123 --member='user:PRINCIPAL_EMAIL' \
            --role='ROLE_ID' \
            --project=PROJECT_ID

    To add an IAM policy binding for a Tag Key with the name 'env' under
    'organization/456' for the role of 'roles/resourcemanager.tagUser' for the
    user 'PRINCIPAL_EMAIL', run:

        $ gcloud resource-manager tags keys add-iam-policy-binding 456/env \
            --member='user:PRINCIPAL_EMAIL' \
            --role='roles/resourcemanager.tagUser' \
            --project=PROJECT_ID

    See https://cloud.google.com/iam/docs/managing-policies for details of
    policy role and member types.

POSITIONAL ARGUMENTS
     RESOURCE_NAME
        Resource name or namespaced name. The resource name should be in the
        form {resource_type}/{numeric_id}. The namespaced name should be in the
        form {org_id}/{short_name} where short_name must be 1-63 characters,
        beginning and ending with an alphanumeric character ([a-z0-9A-Z]) with
        dashes (-), underscores ( _ ), dots (.), and alphanumerics between.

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

NOTES
    These variants are also available:

        $ gcloud alpha resource-manager tags keys add-iam-policy-binding

        $ gcloud beta resource-manager tags keys add-iam-policy-binding
```

### gcloud resource-manager tags keys create

Adapted (not in the official docs): in this help text, the `create` example adds `--project=PROJECT_ID` as the project that gcloud uses for the request (quota and billing; it does not select the target); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud resource-manager tags keys create - creates a TagKey resource under
        the specified tag parent

SYNOPSIS
    gcloud resource-manager tags keys create (SHORT_NAME --parent=PARENT)
        [--allowed-values-regex=ALLOWED_VALUES_REGEX] [--async]
        [--description=DESCRIPTION] [--purpose=PURPOSE]
        [--purpose-data=[network=NETWORK],[organization=ORGANIZATION]]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a TagKey with the name env under 'organizations/123' with
    description 'description', run:

        $ gcloud resource-manager tags keys create env \
        --parent=organizations/123 --description=description \
        --project=PROJECT_ID

POSITIONAL ARGUMENTS
     TagKey.

     This must be specified.

       SHORT_NAME
          User specified, friendly name of the TagKey or TagValue. The field
          must be 1-63 characters, beginning and ending with an alphanumeric
          character ([a-z0-9A-Z]) with dashes (-), underscores ( _ ), dots (.),
          and alphanumerics between.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --parent=PARENT
          Parent of the TagKey in the form of organizations/{org_id}.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

FLAGS
     --allowed-values-regex=ALLOWED_VALUES_REGEX
        User-assigned regex of allowed short names of TagValues under a TagKey.

     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        User-assigned description of the TagKey or TagValue. Must not exceed
        256 characters.

     --purpose=PURPOSE
        Purpose specifier of the TagKey that can only be set on creation.
        Specifying this field adds additional validation from the policy system
        that corresponds to the purpose. PURPOSE must be one of: GCE_FIREWALL,
        DATA_GOVERNANCE.

     --purpose-data=[network=NETWORK],[organization=ORGANIZATION]
        Purpose data of the TagKey that can only be set on creation. This data
        is validated by the policy system that corresponds to the purpose.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha resource-manager tags keys create

        $ gcloud beta resource-manager tags keys create
```

### gcloud resource-manager tags keys delete

Adapted (not in the official docs): in this help text, the `delete` example adds `--project=PROJECT_ID` as the project that gcloud uses for the request (quota and billing; it does not select the target); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud resource-manager tags keys delete - deletes the specified TagKey
        resource

SYNOPSIS
    gcloud resource-manager tags keys delete RESOURCE_NAME [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Deletes the TagKey resource given the TagKey's parent and short name or the
    TagKey's numeric id.

EXAMPLES
    To delete a TagKey with id 123, run:

        $ gcloud resource-manager tags keys delete tagKeys/123 \
            --project=PROJECT_ID

    To delete a TagKey named env under organization 456, run:

        $ gcloud resource-manager tags keys delete 456/env \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     RESOURCE_NAME
        Resource name or namespaced name. The resource name should be in the
        form {resource_type}/{numeric_id}. The namespaced name should be in the
        form {org_id}/{short_name} where short_name must be 1-63 characters,
        beginning and ending with an alphanumeric character ([a-z0-9A-Z]) with
        dashes (-), underscores ( _ ), dots (.), and alphanumerics between.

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
    These variants are also available:

        $ gcloud alpha resource-manager tags keys delete

        $ gcloud beta resource-manager tags keys delete
```

### gcloud resource-manager tags keys describe

Adapted (not in the official docs): in this help text, the `describe` example adds `--project=PROJECT_ID` as the project that gcloud uses for the request (quota and billing; it does not select the target), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud resource-manager tags keys describe - describes a TagKey resource

SYNOPSIS
    gcloud resource-manager tags keys describe RESOURCE_NAME
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Gets metadata for a TagKey resource given the TagKey's resource name or
    namespaced name.

EXAMPLES
    To describe a TagKey with id '123', run:

        $ gcloud resource-manager tags keys describe tagkeys/123 \
            --project=PROJECT_ID

    To describe a TagKey with the name 'env' under organizations '456', run:

        $ gcloud resource-manager tags keys describe 456/env \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     RESOURCE_NAME
        Resource name or namespaced name. The resource name should be in the
        form {resource_type}/{numeric_id}. The namespaced name should be in the
        form {org_id}/{short_name} where short_name must be 1-63 characters,
        beginning and ending with an alphanumeric character ([a-z0-9A-Z]) with
        dashes (-), underscores ( _ ), dots (.), and alphanumerics between.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha resource-manager tags keys describe

        $ gcloud beta resource-manager tags keys describe
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud resource-manager tags keys describe tagKeys/123 \
    --project=PROJECT_ID
```

### gcloud resource-manager tags keys get-iam-policy

Adapted (not in the official docs): in this help text, the IAM policy examples name the project that gcloud uses for the request (`--project=PROJECT_ID`; quota and billing, not the target); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud resource-manager tags keys get-iam-policy - gets the IAM policy for
        a TagKey resource

SYNOPSIS
    gcloud resource-manager tags keys get-iam-policy RESOURCE_NAME
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Returns the IAM policy for a TagKey resource given the TagKey's display
    name and parent or the TagKey's numeric id.

EXAMPLES
    To get the IAM policy for a TagKey with id '123', run:

        $ gcloud resource-manager tags keys get-iam-policy tagKeys/123 \
            --project=PROJECT_ID

    To get the IAM policy for a TagKey with the name 'env' under
    'organizations/456', run:

        $ gcloud resource-manager tags keys get-iam-policy 456/env \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     RESOURCE_NAME
        Resource name or namespaced name. The resource name should be in the
        form {resource_type}/{numeric_id}. The namespaced name should be in the
        form {org_id}/{short_name} where short_name must be 1-63 characters,
        beginning and ending with an alphanumeric character ([a-z0-9A-Z]) with
        dashes (-), underscores ( _ ), dots (.), and alphanumerics between.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha resource-manager tags keys get-iam-policy

        $ gcloud beta resource-manager tags keys get-iam-policy
```

### gcloud resource-manager tags keys list

```text
NAME
    gcloud resource-manager tags keys list - lists TagKeys under the specified
        parent resource

SYNOPSIS
    gcloud resource-manager tags keys list --parent=PARENT
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all the TagKeys under 'organizations/123', run:

        $ gcloud resource-manager tags keys list --parent='organizations/123'

REQUIRED FLAGS
     --parent=PARENT
        Parent of the TagKey in the form of organizations/{org_id}.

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

        $ gcloud alpha resource-manager tags keys list

        $ gcloud beta resource-manager tags keys list
```

### gcloud resource-manager tags keys remove-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the project that gcloud uses for the request (`--project=PROJECT_ID`; quota and billing, not the target), use placeholders for principals on real email domains and use the `ROLE_ID` placeholder, also in their descriptions, for role IDs that are not in the IAM roles reference (Notes); the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud resource-manager tags keys remove-iam-policy-binding - removes a
        policy binding from the IAM policy of a TagKey

SYNOPSIS
    gcloud resource-manager tags keys remove-iam-policy-binding RESOURCE_NAME
        --member=PRINCIPAL --role=ROLE
        [--all | --condition=[KEY=VALUE,...]
          | --condition-from-file=PATH_TO_FILE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Removes an IAM policy binding for a TagKey resource given the binding and
    an identifier for the TagKey. The identifier can be the TagKey's
    parent/short name or the TagKey's ID in the form: tagKeys/{numeric_id}.

EXAMPLES
    To remove an IAM policy binding for the role of 'ROLE_ID' for the user
    'PRINCIPAL_EMAIL' on the tagKey 'tagKeys/123', run:

        $ gcloud resource-manager tags keys remove-iam-policy-binding \
            tagKeys/123 --member='user:PRINCIPAL_EMAIL' \
            --role='ROLE_ID' \
            --project=PROJECT_ID

    To remove an IAM policy binding for a TagKey with the name 'env' under
    'organization/456' for the role of 'roles/resourcemanager.tagUser' for the
    user 'PRINCIPAL_EMAIL', run:

        $ gcloud resource-manager tags keys remove-iam-policy-binding \
            456/env --member='user:PRINCIPAL_EMAIL' \
            --role='roles/resourcemanager.tagUser' \
            --project=PROJECT_ID

    See https://cloud.google.com/iam/docs/managing-policies for details of
    policy role and member types.

POSITIONAL ARGUMENTS
     RESOURCE_NAME
        Resource name or namespaced name. The resource name should be in the
        form {resource_type}/{numeric_id}. The namespaced name should be in the
        form {org_id}/{short_name} where short_name must be 1-63 characters,
        beginning and ending with an alphanumeric character ([a-z0-9A-Z]) with
        dashes (-), underscores ( _ ), dots (.), and alphanumerics between.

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

NOTES
    These variants are also available:

        $ gcloud alpha resource-manager tags keys remove-iam-policy-binding

        $ gcloud beta resource-manager tags keys remove-iam-policy-binding
```

### gcloud resource-manager tags keys set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` examples are removed because they replace the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud resource-manager tags keys set-iam-policy - sets IAM policy for a
        TagKey resource

SYNOPSIS
    gcloud resource-manager tags keys set-iam-policy RESOURCE_NAME POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Sets the IAM policy for a TagKey resource given the TagKey's display name
    and parent or the TagKey's numeric id and a file encoded in JSON or YAML
    that contains the IAM policy.

POSITIONAL ARGUMENTS
     RESOURCE_NAME
        Resource name or namespaced name. The resource name should be in the
        form {resource_type}/{numeric_id}. The namespaced name should be in the
        form {org_id}/{short_name} where short_name must be 1-63 characters,
        beginning and ending with an alphanumeric character ([a-z0-9A-Z]) with
        dashes (-), underscores ( _ ), dots (.), and alphanumerics between.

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

NOTES
    These variants are also available:

        $ gcloud alpha resource-manager tags keys set-iam-policy

        $ gcloud beta resource-manager tags keys set-iam-policy
```

Adapted (not in the official docs): read-only examples in place of the removed `set-iam-policy` examples; they show the current IAM policy of the same resource and change nothing (see Notes).

```bash
gcloud resource-manager tags keys get-iam-policy tagKeys/123 \
    --project=PROJECT_ID

gcloud resource-manager tags keys get-iam-policy 456/env \
    --project=PROJECT_ID
```

### gcloud resource-manager tags keys update

Adapted (not in the official docs): in this help text, the `update` example adds `--project=PROJECT_ID` as the project that gcloud uses for the request (quota and billing; it does not select the target); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud resource-manager tags keys update - updates the specified TagKey
        resource's description

SYNOPSIS
    gcloud resource-manager tags keys update RESOURCE_NAME
        [--allowed-values-regex=ALLOWED_VALUES_REGEX] [--async]
        [--description=DESCRIPTION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Updates the TagKey's description given the TagKey's parent and short name
    or the TagKey's numeric id.

EXAMPLES
    To update a TagKey with id 123, run:

        $ gcloud resource-manager tags keys update tagKeys/123 \
            --description=foobar --allowed-values-regex=.* \
            --project=PROJECT_ID

    To update a TagKey named env under organization 456, run:

        $ gcloud resource-manager tags keys update 456/env \
            --description=foobar --allowed-values-regex=.* \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     RESOURCE_NAME
        Resource name or namespaced name. The resource name should be in the
        form {resource_type}/{numeric_id}. The namespaced name should be in the
        form {org_id}/{short_name} where short_name must be 1-63 characters,
        beginning and ending with an alphanumeric character ([a-z0-9A-Z]) with
        dashes (-), underscores ( _ ), dots (.), and alphanumerics between.

FLAGS
     --allowed-values-regex=ALLOWED_VALUES_REGEX
        User-assigned regex of allowed short names of TagValues under a TagKey.

     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        User-assigned description of the TagKey or TagValue. Must not exceed
        256 characters.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha resource-manager tags keys update

        $ gcloud beta resource-manager tags keys update
```

### gcloud beta resource-manager tags keys add-iam-policy-binding

```text
NAME
    gcloud beta resource-manager tags keys add-iam-policy-binding - adds a
        policy binding to the IAM policy of a TagKey

SYNOPSIS
    gcloud beta resource-manager tags keys add-iam-policy-binding RESOURCE_NAME
        --member=PRINCIPAL --role=ROLE
        [--condition=[KEY=VALUE,...] | --condition-from-file=PATH_TO_FILE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta resource-manager tags keys create

```text
NAME
    gcloud beta resource-manager tags keys create - creates a TagKey resource
        under the specified tag parent

SYNOPSIS
    gcloud beta resource-manager tags keys create (SHORT_NAME --parent=PARENT)
        [--allowed-values-regex=ALLOWED_VALUES_REGEX] [--async]
        [--description=DESCRIPTION] [--purpose=PURPOSE]
        [--purpose-data=[network=NETWORK],[organization=ORGANIZATION]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta resource-manager tags keys delete

```text
NAME
    gcloud beta resource-manager tags keys delete - deletes the specified
        TagKey resource

SYNOPSIS
    gcloud beta resource-manager tags keys delete RESOURCE_NAME [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta resource-manager tags keys describe

```text
NAME
    gcloud beta resource-manager tags keys describe - describes a TagKey
        resource

SYNOPSIS
    gcloud beta resource-manager tags keys describe RESOURCE_NAME
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta resource-manager tags keys get-iam-policy

```text
NAME
    gcloud beta resource-manager tags keys get-iam-policy - gets the IAM policy
        for a TagKey resource

SYNOPSIS
    gcloud beta resource-manager tags keys get-iam-policy RESOURCE_NAME
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta resource-manager tags keys list

```text
NAME
    gcloud beta resource-manager tags keys list - lists TagKeys under the
        specified parent resource

SYNOPSIS
    gcloud beta resource-manager tags keys list --parent=PARENT
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta resource-manager tags keys remove-iam-policy-binding

```text
NAME
    gcloud beta resource-manager tags keys remove-iam-policy-binding - removes
        a policy binding from the IAM policy of a TagKey

SYNOPSIS
    gcloud beta resource-manager tags keys remove-iam-policy-binding
        RESOURCE_NAME --member=PRINCIPAL --role=ROLE
        [--all | --condition=[KEY=VALUE,...]
          | --condition-from-file=PATH_TO_FILE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta resource-manager tags keys set-iam-policy

```text
NAME
    gcloud beta resource-manager tags keys set-iam-policy - sets IAM policy for
        a TagKey resource

SYNOPSIS
    gcloud beta resource-manager tags keys set-iam-policy RESOURCE_NAME
        POLICY_FILE [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta resource-manager tags keys update

```text
NAME
    gcloud beta resource-manager tags keys update - updates the specified
        TagKey resource's description

SYNOPSIS
    gcloud beta resource-manager tags keys update RESOURCE_NAME
        [--allowed-values-regex=ALLOWED_VALUES_REGEX] [--async]
        [--description=DESCRIPTION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha resource-manager tags keys add-iam-policy-binding

```text
NAME
    gcloud alpha resource-manager tags keys add-iam-policy-binding - adds a
        policy binding to the IAM policy of a TagKey

SYNOPSIS
    gcloud alpha resource-manager tags keys add-iam-policy-binding
        RESOURCE_NAME --member=PRINCIPAL --role=ROLE
        [--condition=[KEY=VALUE,...] | --condition-from-file=PATH_TO_FILE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha resource-manager tags keys create

```text
NAME
    gcloud alpha resource-manager tags keys create - creates a TagKey resource
        under the specified tag parent

SYNOPSIS
    gcloud alpha resource-manager tags keys create (SHORT_NAME --parent=PARENT)
        [--allowed-values-regex=ALLOWED_VALUES_REGEX] [--async]
        [--description=DESCRIPTION] [--purpose=PURPOSE]
        [--purpose-data=[network=NETWORK],[organization=ORGANIZATION]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha resource-manager tags keys delete

```text
NAME
    gcloud alpha resource-manager tags keys delete - deletes the specified
        TagKey resource

SYNOPSIS
    gcloud alpha resource-manager tags keys delete RESOURCE_NAME [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha resource-manager tags keys describe

```text
NAME
    gcloud alpha resource-manager tags keys describe - describes a TagKey
        resource

SYNOPSIS
    gcloud alpha resource-manager tags keys describe RESOURCE_NAME
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha resource-manager tags keys get-iam-policy

```text
NAME
    gcloud alpha resource-manager tags keys get-iam-policy - gets the IAM
        policy for a TagKey resource

SYNOPSIS
    gcloud alpha resource-manager tags keys get-iam-policy RESOURCE_NAME
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha resource-manager tags keys list

```text
NAME
    gcloud alpha resource-manager tags keys list - lists TagKeys under the
        specified parent resource

SYNOPSIS
    gcloud alpha resource-manager tags keys list --parent=PARENT
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha resource-manager tags keys remove-iam-policy-binding

```text
NAME
    gcloud alpha resource-manager tags keys remove-iam-policy-binding - removes
        a policy binding from the IAM policy of a TagKey

SYNOPSIS
    gcloud alpha resource-manager tags keys remove-iam-policy-binding
        RESOURCE_NAME --member=PRINCIPAL --role=ROLE
        [--all | --condition=[KEY=VALUE,...]
          | --condition-from-file=PATH_TO_FILE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha resource-manager tags keys set-iam-policy

```text
NAME
    gcloud alpha resource-manager tags keys set-iam-policy - sets IAM policy
        for a TagKey resource

SYNOPSIS
    gcloud alpha resource-manager tags keys set-iam-policy RESOURCE_NAME
        POLICY_FILE [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha resource-manager tags keys update

```text
NAME
    gcloud alpha resource-manager tags keys update - updates the specified
        TagKey resource's description

SYNOPSIS
    gcloud alpha resource-manager tags keys update RESOURCE_NAME
        [--allowed-values-regex=ALLOWED_VALUES_REGEX] [--async]
        [--description=DESCRIPTION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud resource-manager tags keys add-iam-policy-binding` | `RESOURCE_NAME` | POSITIONAL ARGUMENTS | Resource name or namespaced name. |
| `gcloud resource-manager tags keys add-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to add the binding for. |
| `gcloud resource-manager tags keys add-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | Role name to assign to the principal. |
| `gcloud resource-manager tags keys add-iam-policy-binding` | `--condition=[KEY=VALUE,...]` | OPTIONAL FLAGS | A condition to include in the binding. |
| `gcloud resource-manager tags keys add-iam-policy-binding` | `--condition-from-file=PATH_TO_FILE` | OPTIONAL FLAGS | Path to a local JSON or YAML file that defines the condition. |
| `gcloud resource-manager tags keys create` | `SHORT_NAME` | POSITIONAL ARGUMENTS | User specified, friendly name of the TagKey or TagValue. |
| `gcloud resource-manager tags keys create` | `--parent=PARENT` | POSITIONAL ARGUMENTS | Parent of the TagKey in the form of organizations/{org\_id}. |
| `gcloud resource-manager tags keys create` | `--allowed-values-regex=ALLOWED_VALUES_REGEX` | FLAGS | User-assigned regex of allowed short names of TagValues under a TagKey. |
| `gcloud resource-manager tags keys create` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud resource-manager tags keys create` | `--description=DESCRIPTION` | FLAGS | User-assigned description of the TagKey or TagValue. |
| `gcloud resource-manager tags keys create` | `--purpose=PURPOSE` | FLAGS | Purpose specifier of the TagKey that can only be set on creation. |
| `gcloud resource-manager tags keys create` | `--purpose-data=[network=NETWORK],[organization=ORGANIZATION]` | FLAGS | Purpose data of the TagKey that can only be set on creation. |
| `gcloud resource-manager tags keys delete` | `RESOURCE_NAME` | POSITIONAL ARGUMENTS | Resource name or namespaced name. |
| `gcloud resource-manager tags keys delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud resource-manager tags keys describe` | `RESOURCE_NAME` | POSITIONAL ARGUMENTS | Resource name or namespaced name. |
| `gcloud resource-manager tags keys get-iam-policy` | `RESOURCE_NAME` | POSITIONAL ARGUMENTS | Resource name or namespaced name. |
| `gcloud resource-manager tags keys list` | `--parent=PARENT` | REQUIRED FLAGS | Parent of the TagKey in the form of organizations/{org\_id}. |
| `gcloud resource-manager tags keys list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud resource-manager tags keys list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud resource-manager tags keys list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud resource-manager tags keys list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud resource-manager tags keys list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud resource-manager tags keys remove-iam-policy-binding` | `RESOURCE_NAME` | POSITIONAL ARGUMENTS | Resource name or namespaced name. |
| `gcloud resource-manager tags keys remove-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to remove the binding for. |
| `gcloud resource-manager tags keys remove-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | The role to remove the principal from. |
| `gcloud resource-manager tags keys remove-iam-policy-binding` | `--all` | OPTIONAL FLAGS | Remove all bindings with this role and principal, irrespective of any conditions. |
| `gcloud resource-manager tags keys remove-iam-policy-binding` | `--condition=[KEY=VALUE,...]` | OPTIONAL FLAGS | The condition of the binding that you want to remove. |
| `gcloud resource-manager tags keys remove-iam-policy-binding` | `--condition-from-file=PATH_TO_FILE` | OPTIONAL FLAGS | Path to a local JSON or YAML file that defines the condition. |
| `gcloud resource-manager tags keys set-iam-policy` | `RESOURCE_NAME` | POSITIONAL ARGUMENTS | Resource name or namespaced name. |
| `gcloud resource-manager tags keys set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |
| `gcloud resource-manager tags keys update` | `RESOURCE_NAME` | POSITIONAL ARGUMENTS | Resource name or namespaced name. |
| `gcloud resource-manager tags keys update` | `--allowed-values-regex=ALLOWED_VALUES_REGEX` | FLAGS | User-assigned regex of allowed short names of TagValues under a TagKey. |
| `gcloud resource-manager tags keys update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud resource-manager tags keys update` | `--description=DESCRIPTION` | FLAGS | User-assigned description of the TagKey or TagValue. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (IAM policy examples): the `add-iam-policy-binding` / `remove-iam-policy-binding` examples in `gcloud help` pass a short resource ID without `--project`, the examples here add `--project=PROJECT_ID` (replace it with your project). These resources are identified by their own ID (a numeric folder or organization ID, `tagKeys/...`, `tagValues/...` or a full resource name), so `--project` does not select the target: it sets only the project that gcloud uses for the request (quota and billing). Check the target resource by its ID before changing the binding.
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.
- Role ID: `gcloud help` writes `roles/editor` in the example and its description, but it is not listed in the IAM roles reference pages of the gcp-* skills (generated from the roles-permissions pages retrieved 2026-11-14), so this page uses the `ROLE_ID` placeholder in both (Adapted); replace it with the ID of the role to grant or to remove.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property; the examples here use `--project=PROJECT_ID` (replace it with your project). These resources are identified by their own ID (a numeric folder or organization ID, `tagKeys/...`, `tagValues/...` or a full resource name), so `--project` does not select the target: it sets only the project that gcloud uses for the request (quota and billing). Replace the resource IDs in the example with your values, and check the target first by its ID and parent with the `describe` command of the same group where it exists.
- Corrected from the official docs (IAM policy examples): the `get-iam-policy` examples in `gcloud help` pass a short resource ID without `--project`, the examples here add `--project=PROJECT_ID` (replace it with your project). These resources are identified by their own ID (a numeric folder or organization ID, `tagKeys/...`, `tagValues/...` or a full resource name), so `--project` does not select the target: it sets only the project that gcloud uses for the request (quota and billing).
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `test-user@gmail.com`, `test123@example.domain.com`, `domain:example.domain.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `test-user@example.com` for `test-user@gmail.com`, `SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com` for `test123@example.domain.com`, `domain:example.com` for `domain:example.domain.com`.
- Corrected from the official docs (IAM policy examples): the IAM examples in `gcloud help` use `test-user@gmail.com`, an address on a real email domain rather than a reserved example domain, so running them unchanged `add-iam-policy-binding` would grant the role to the account if it exists and `remove-iam-policy-binding` would remove a matching existing binding, revoking the account's access; the examples here use `PRINCIPAL_EMAIL` for `test-user@gmail.com` (replace it with the principal you have approval to change).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (resource IDs are written as placeholders only where the Adapted line of the example says so; otherwise they are kept as the help gives them), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same resource ID (and, where the command takes one, location) as the change. Other read-only examples keep the project as the help gives it.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): `tagkeys/...` in the example is corrected to `tagKeys/...`, the TagKey resource name format (`tagKeys/{numeric_id}`).
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/resource-manager/tags/keys (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
