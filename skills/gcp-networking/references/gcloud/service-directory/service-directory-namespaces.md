---
source: https://docs.cloud.google.com/sdk/gcloud/reference/service-directory/namespaces
---

# gcloud service-directory namespaces

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud service-directory namespaces add-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains, use the `ROLE_ID` placeholder, also in their descriptions, for role IDs that are not in the IAM roles reference (Notes) and name the existing resources with placeholders (`NAMESPACE_ID`), also in their descriptions; the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud service-directory namespaces add-iam-policy-binding - adds IAM
        policy binding to a namespace

SYNOPSIS
    gcloud service-directory namespaces add-iam-policy-binding
        (NAMESPACE : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Adds IAM policy binding to a namespace.

EXAMPLES
    To add an IAM policy binding to a Service Directory namespace, run:

        $ gcloud service-directory namespaces add-iam-policy-binding \
            NAMESPACE_ID --location=us-east1 --role=ROLE_ID \
            --member=user:PRINCIPAL_EMAIL \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Namespace resource - The Service Directory namespace to add IAM policy
     binding to. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument namespace on the command line with a fully
        specified name;
      * set the property core/project.

     This must be specified.

       NAMESPACE
          ID of the namespace or fully qualified identifier for the namespace.

          To set the namespace attribute:
          + provide the argument namespace on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The name of the region for the namespace.

          To set the location attribute:
          + provide the argument namespace on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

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

NOTES
    These variants are also available:

        $ gcloud alpha service-directory namespaces add-iam-policy-binding

        $ gcloud beta service-directory namespaces add-iam-policy-binding
```

### gcloud service-directory namespaces create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud service-directory namespaces create - creates a namespace

SYNOPSIS
    gcloud service-directory namespaces create
        (NAMESPACE : --location=LOCATION) [--labels=[KEY=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Creates a namespace.

EXAMPLES
    To create a Service Directory namespace, run:

        $ gcloud service-directory namespaces create my-namespace \
            --location=us-east1 --labels=a=b,c=d \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Namespace resource - The Service Directory namespace to create. The
     namespace id must be 1-63 characters long and match the regular expression
     [a-z](?:[-a-z0-9]{0,61}[a-z0-9])? which means the first character must be
     a lowercase letter, and all following characters must be a dash, lowercase
     letter, or digit, except the last character, which cannot be a dash. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument namespace on the command line with a fully
        specified name;
      * set the property core/project.

     This must be specified.

       NAMESPACE
          ID of the namespace or fully qualified identifier for the namespace.

          To set the namespace attribute:
          + provide the argument namespace on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The name of the region for the namespace.

          To set the location attribute:
          + provide the argument namespace on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

FLAGS
     --labels=[KEY=VALUE,...]
        Resource labels associated with the namespace.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha service-directory namespaces create

        $ gcloud beta service-directory namespaces create
```

### gcloud service-directory namespaces delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAMESPACE_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud service-directory namespaces delete - deletes a namespace

SYNOPSIS
    gcloud service-directory namespaces delete
        (NAMESPACE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Deletes a namespace.

EXAMPLES
    To delete a Service Directory namespace, run:

        $ gcloud service-directory namespaces delete NAMESPACE_ID \
            --location=us-east1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Namespace resource - The Service Directory namespace to delete. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument namespace on the command line with a fully
        specified name;
      * set the property core/project.

     This must be specified.

       NAMESPACE
          ID of the namespace or fully qualified identifier for the namespace.

          To set the namespace attribute:
          + provide the argument namespace on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The name of the region for the namespace.

          To set the location attribute:
          + provide the argument namespace on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha service-directory namespaces delete

        $ gcloud beta service-directory namespaces delete
```

### gcloud service-directory namespaces describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAMESPACE_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud service-directory namespaces describe - describes a namespace

SYNOPSIS
    gcloud service-directory namespaces describe
        (NAMESPACE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describes a namespace.

EXAMPLES
    To describe a Service Directory namespace, run:

        $ gcloud service-directory namespaces describe NAMESPACE_ID \
            --location=us-east1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Namespace resource - The Service Directory namespace to describe. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument namespace on the command line with a fully
        specified name;
      * set the property core/project.

     This must be specified.

       NAMESPACE
          ID of the namespace or fully qualified identifier for the namespace.

          To set the namespace attribute:
          + provide the argument namespace on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The name of the region for the namespace.

          To set the location attribute:
          + provide the argument namespace on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha service-directory namespaces describe

        $ gcloud beta service-directory namespaces describe
```

### gcloud service-directory namespaces get-iam-policy

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the `get-iam-policy` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAMESPACE_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud service-directory namespaces get-iam-policy - gets IAM policy for a
        namespace

SYNOPSIS
    gcloud service-directory namespaces get-iam-policy
        (NAMESPACE : --location=LOCATION) [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Gets IAM policy for a namespace.

EXAMPLES
    To get an IAM policy to a Service Directory namespace, run:

        $ gcloud service-directory namespaces get-iam-policy NAMESPACE_ID \
            --location=us-east1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Namespace resource - The Service Directory namespace for which to get IAM
     policy. The arguments in this group can be used to specify the attributes
     of this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument namespace on the command line with a fully
        specified name;
      * set the property core/project.

     This must be specified.

       NAMESPACE
          ID of the namespace or fully qualified identifier for the namespace.

          To set the namespace attribute:
          + provide the argument namespace on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The name of the region for the namespace.

          To set the location attribute:
          + provide the argument namespace on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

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

        $ gcloud alpha service-directory namespaces get-iam-policy

        $ gcloud beta service-directory namespaces get-iam-policy
```

### gcloud service-directory namespaces list

```text
NAME
    gcloud service-directory namespaces list - lists namespaces

SYNOPSIS
    gcloud service-directory namespaces list --location=LOCATION
        [--filter=EXPRESSION] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Lists namespaces.

EXAMPLES
    To list Service Directory namespaces, run:

        $ gcloud service-directory namespaces list --location=us-east1

REQUIRED FLAGS
     Location resource - The Service Directory location to list. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * set the property core/project.

     This must be specified.

       --location=LOCATION
          ID of the location or fully qualified identifier for the location.

          To set the location attribute:
          + provide the argument --location on the command line.

LIST COMMAND FLAGS
     --filter=EXPRESSION
        Apply a Boolean filter EXPRESSION to each resource item to be listed.
        If the expression evaluates True, then that item is listed. For more
        details and examples of filter expressions, run $ gcloud topic filters.
        This flag interacts with other flags that are applied in this order:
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

        $ gcloud alpha service-directory namespaces list

        $ gcloud beta service-directory namespaces list
```

### gcloud service-directory namespaces remove-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains, use the `ROLE_ID` placeholder, also in their descriptions, for role IDs that are not in the IAM roles reference (Notes) and name the existing resources with placeholders (`NAMESPACE_ID`), also in their descriptions; the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud service-directory namespaces remove-iam-policy-binding - removes IAM
        policy binding from a namespace

SYNOPSIS
    gcloud service-directory namespaces remove-iam-policy-binding
        (NAMESPACE : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Removes IAM policy binding from a namespace.

EXAMPLES
    To remove an IAM policy binding to a Service Directory namespace, run:

        $ gcloud service-directory namespaces remove-iam-policy-binding \
            NAMESPACE_ID --location=us-east1 --role=ROLE_ID \
            --member=user:PRINCIPAL_EMAIL \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Namespace resource - The Service Directory namespace to remove IAM policy
     binding from. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument namespace on the command line with a fully
        specified name;
      * set the property core/project.

     This must be specified.

       NAMESPACE
          ID of the namespace or fully qualified identifier for the namespace.

          To set the namespace attribute:
          + provide the argument namespace on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The name of the region for the namespace.

          To set the location attribute:
          + provide the argument namespace on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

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

NOTES
    These variants are also available:

        $ gcloud alpha service-directory namespaces remove-iam-policy-binding

        $ gcloud beta service-directory namespaces remove-iam-policy-binding
```

### gcloud service-directory namespaces set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud service-directory namespaces set-iam-policy - sets IAM policy for a
        namespace

SYNOPSIS
    gcloud service-directory namespaces set-iam-policy
        (NAMESPACE : --location=LOCATION) POLICY_FILE [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Sets IAM policy for a namespace.

POSITIONAL ARGUMENTS
     Namespace resource - The Service Directory namespace to add IAM policy
     binding to. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument namespace on the command line with a fully
        specified name;
      * set the property core/project.

     This must be specified.

       NAMESPACE
          ID of the namespace or fully qualified identifier for the namespace.

          To set the namespace attribute:
          + provide the argument namespace on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The name of the region for the namespace.

          To set the location attribute:
          + provide the argument namespace on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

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

        $ gcloud alpha service-directory namespaces set-iam-policy

        $ gcloud beta service-directory namespaces set-iam-policy
```

Adapted (not in the official docs): read-only example in place of the removed `set-iam-policy` example; it shows the current IAM policy of the same resource and changes nothing (see Notes).

```bash
gcloud service-directory namespaces get-iam-policy NAMESPACE_ID \
    --location=us-east1 \
    --project=PROJECT_ID
```

### gcloud service-directory namespaces update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAMESPACE_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud service-directory namespaces update - updates a namespace

SYNOPSIS
    gcloud service-directory namespaces update
        (NAMESPACE : --location=LOCATION) [--labels=[KEY=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Updates a namespace.

EXAMPLES
    To update a Service Directory namespace, run:

        $ gcloud service-directory namespaces update NAMESPACE_ID \
            --location=us-east1 --labels=a=b,c=d \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Namespace resource - The Service Directory namespace to update. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument namespace on the command line with a fully
        specified name;
      * set the property core/project.

     This must be specified.

       NAMESPACE
          ID of the namespace or fully qualified identifier for the namespace.

          To set the namespace attribute:
          + provide the argument namespace on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The name of the region for the namespace.

          To set the location attribute:
          + provide the argument namespace on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

FLAGS
     --labels=[KEY=VALUE,...]
        Resource labels associated with the namespace.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha service-directory namespaces update

        $ gcloud beta service-directory namespaces update
```

### gcloud beta service-directory namespaces add-iam-policy-binding

```text
NAME
    gcloud beta service-directory namespaces add-iam-policy-binding - adds IAM
        policy binding to a namespace

SYNOPSIS
    gcloud beta service-directory namespaces add-iam-policy-binding
        (NAMESPACE : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta service-directory namespaces create

```text
NAME
    gcloud beta service-directory namespaces create - creates a namespace

SYNOPSIS
    gcloud beta service-directory namespaces create
        (NAMESPACE : --location=LOCATION) [--labels=[KEY=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta service-directory namespaces delete

```text
NAME
    gcloud beta service-directory namespaces delete - deletes a namespace

SYNOPSIS
    gcloud beta service-directory namespaces delete
        (NAMESPACE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta service-directory namespaces describe

```text
NAME
    gcloud beta service-directory namespaces describe - describes a namespace

SYNOPSIS
    gcloud beta service-directory namespaces describe
        (NAMESPACE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta service-directory namespaces get-iam-policy

```text
NAME
    gcloud beta service-directory namespaces get-iam-policy - gets IAM policy
        for a namespace

SYNOPSIS
    gcloud beta service-directory namespaces get-iam-policy
        (NAMESPACE : --location=LOCATION) [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta service-directory namespaces list

```text
NAME
    gcloud beta service-directory namespaces list - lists namespaces

SYNOPSIS
    gcloud beta service-directory namespaces list --location=LOCATION
        [--filter=EXPRESSION] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta service-directory namespaces remove-iam-policy-binding

```text
NAME
    gcloud beta service-directory namespaces remove-iam-policy-binding -
        removes IAM policy binding from a namespace

SYNOPSIS
    gcloud beta service-directory namespaces remove-iam-policy-binding
        (NAMESPACE : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta service-directory namespaces set-iam-policy

```text
NAME
    gcloud beta service-directory namespaces set-iam-policy - sets IAM policy
        for a namespace

SYNOPSIS
    gcloud beta service-directory namespaces set-iam-policy
        (NAMESPACE : --location=LOCATION) POLICY_FILE [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta service-directory namespaces update

```text
NAME
    gcloud beta service-directory namespaces update - updates a namespace

SYNOPSIS
    gcloud beta service-directory namespaces update
        (NAMESPACE : --location=LOCATION) [--labels=[KEY=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha service-directory namespaces add-iam-policy-binding

```text
NAME
    gcloud alpha service-directory namespaces add-iam-policy-binding - adds IAM
        policy binding to a namespace

SYNOPSIS
    gcloud alpha service-directory namespaces add-iam-policy-binding
        (NAMESPACE : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha service-directory namespaces create

```text
NAME
    gcloud alpha service-directory namespaces create - creates a namespace

SYNOPSIS
    gcloud alpha service-directory namespaces create
        (NAMESPACE : --location=LOCATION) [--labels=[KEY=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha service-directory namespaces delete

```text
NAME
    gcloud alpha service-directory namespaces delete - deletes a namespace

SYNOPSIS
    gcloud alpha service-directory namespaces delete
        (NAMESPACE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha service-directory namespaces describe

```text
NAME
    gcloud alpha service-directory namespaces describe - describes a namespace

SYNOPSIS
    gcloud alpha service-directory namespaces describe
        (NAMESPACE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha service-directory namespaces get-iam-policy

```text
NAME
    gcloud alpha service-directory namespaces get-iam-policy - gets IAM policy
        for a namespace

SYNOPSIS
    gcloud alpha service-directory namespaces get-iam-policy
        (NAMESPACE : --location=LOCATION) [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha service-directory namespaces list

```text
NAME
    gcloud alpha service-directory namespaces list - lists namespaces

SYNOPSIS
    gcloud alpha service-directory namespaces list --location=LOCATION
        [--filter=EXPRESSION] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha service-directory namespaces remove-iam-policy-binding

```text
NAME
    gcloud alpha service-directory namespaces remove-iam-policy-binding -
        removes IAM policy binding from a namespace

SYNOPSIS
    gcloud alpha service-directory namespaces remove-iam-policy-binding
        (NAMESPACE : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha service-directory namespaces set-iam-policy

```text
NAME
    gcloud alpha service-directory namespaces set-iam-policy - sets IAM policy
        for a namespace

SYNOPSIS
    gcloud alpha service-directory namespaces set-iam-policy
        (NAMESPACE : --location=LOCATION) POLICY_FILE [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha service-directory namespaces update

```text
NAME
    gcloud alpha service-directory namespaces update - updates a namespace

SYNOPSIS
    gcloud alpha service-directory namespaces update
        (NAMESPACE : --location=LOCATION) [--labels=[KEY=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud service-directory namespaces add-iam-policy-binding` | `NAMESPACE` | POSITIONAL ARGUMENTS | ID of the namespace or fully qualified identifier for the namespace. |
| `gcloud service-directory namespaces add-iam-policy-binding` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The name of the region for the namespace. |
| `gcloud service-directory namespaces add-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to add the binding for. |
| `gcloud service-directory namespaces add-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | Role name to assign to the principal. |
| `gcloud service-directory namespaces create` | `NAMESPACE` | POSITIONAL ARGUMENTS | ID of the namespace or fully qualified identifier for the namespace. |
| `gcloud service-directory namespaces create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The name of the region for the namespace. |
| `gcloud service-directory namespaces create` | `--labels=[KEY=VALUE,...]` | FLAGS | Resource labels associated with the namespace. |
| `gcloud service-directory namespaces delete` | `NAMESPACE` | POSITIONAL ARGUMENTS | ID of the namespace or fully qualified identifier for the namespace. |
| `gcloud service-directory namespaces delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The name of the region for the namespace. |
| `gcloud service-directory namespaces describe` | `NAMESPACE` | POSITIONAL ARGUMENTS | ID of the namespace or fully qualified identifier for the namespace. |
| `gcloud service-directory namespaces describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The name of the region for the namespace. |
| `gcloud service-directory namespaces get-iam-policy` | `NAMESPACE` | POSITIONAL ARGUMENTS | ID of the namespace or fully qualified identifier for the namespace. |
| `gcloud service-directory namespaces get-iam-policy` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The name of the region for the namespace. |
| `gcloud service-directory namespaces get-iam-policy` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud service-directory namespaces get-iam-policy` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud service-directory namespaces get-iam-policy` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud service-directory namespaces get-iam-policy` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud service-directory namespaces list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud service-directory namespaces list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud service-directory namespaces list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud service-directory namespaces list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud service-directory namespaces remove-iam-policy-binding` | `NAMESPACE` | POSITIONAL ARGUMENTS | ID of the namespace or fully qualified identifier for the namespace. |
| `gcloud service-directory namespaces remove-iam-policy-binding` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The name of the region for the namespace. |
| `gcloud service-directory namespaces remove-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to remove the binding for. |
| `gcloud service-directory namespaces remove-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | The role to remove the principal from. |
| `gcloud service-directory namespaces set-iam-policy` | `NAMESPACE` | POSITIONAL ARGUMENTS | ID of the namespace or fully qualified identifier for the namespace. |
| `gcloud service-directory namespaces set-iam-policy` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The name of the region for the namespace. |
| `gcloud service-directory namespaces set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |
| `gcloud service-directory namespaces update` | `NAMESPACE` | POSITIONAL ARGUMENTS | ID of the namespace or fully qualified identifier for the namespace. |
| `gcloud service-directory namespaces update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The name of the region for the namespace. |
| `gcloud service-directory namespaces update` | `--labels=[KEY=VALUE,...]` | FLAGS | Resource labels associated with the namespace. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (IAM policy examples): the `add-iam-policy-binding` / `remove-iam-policy-binding` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and a same-named resource in another project could get the binding changed; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name). Existing resources that these examples name with fixed names (such as `my-auth-provider`) are written as placeholders (`NAMESPACE_ID`), also in their descriptions.
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.
- Role ID: `gcloud help` writes `roles/owner` in the example and its description, but it is not listed in the IAM roles reference pages of the gcp-* skills (generated from the roles-permissions pages retrieved 2026-11-14), so this page uses the `ROLE_ID` placeholder in both (Adapted); replace it with the ID of the role to grant or to remove.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`NAMESPACE_ID`), also in their descriptions.
- Corrected from the official docs (IAM policy examples): the `get-iam-policy` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `test-user@gmail.com`, `test123@example.domain.com`, `domain:example.domain.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `test-user@example.com` for `test-user@gmail.com`, `SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com` for `test123@example.domain.com`, `domain:example.com` for `domain:example.domain.com`.
- Corrected from the official docs (IAM policy examples): the IAM examples in `gcloud help` use `foo@gmail.com`, an address on a real email domain rather than a reserved example domain, so running them unchanged `add-iam-policy-binding` would grant the role to the account if it exists and `remove-iam-policy-binding` would remove a matching existing binding, revoking the account's access; the examples here use `PRINCIPAL_EMAIL` for `foo@gmail.com` (replace it with the principal you have approval to change).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` / `get-iam-policy` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/service-directory/namespaces (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
