---
source: https://docs.cloud.google.com/sdk/gcloud/reference/service-directory/services
---

# gcloud service-directory services

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud service-directory services add-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains, use the `ROLE_ID` placeholder, also in their descriptions, for role IDs that are not in the IAM roles reference (Notes) and name the existing resources with placeholders (`NAMESPACE_ID`, `SERVICE_ID`), also in their descriptions; the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud service-directory services add-iam-policy-binding - adds IAM policy
        binding to a service

SYNOPSIS
    gcloud service-directory services add-iam-policy-binding
        (SERVICE : --location=LOCATION --namespace=NAMESPACE)
        --member=PRINCIPAL --role=ROLE [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Adds IAM policy binding to a service.

EXAMPLES
    To add an IAM policy binding to a Service Directory service, run:

        $ gcloud service-directory services add-iam-policy-binding \
            SERVICE_ID --namespace=NAMESPACE_ID --location=us-east1 \
            --role=ROLE_ID --member=user:PRINCIPAL_EMAIL \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Service resource - The Service Directory service to add IAM policy binding
     to. The arguments in this group can be used to specify the attributes of
     this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument service on the command line with a fully
        specified name;
      * set the property core/project.

     This must be specified.

       SERVICE
          ID of the service or fully qualified identifier for the service.

          To set the service attribute:
          + provide the argument service on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The name of the region for the service.

          To set the location attribute:
          + provide the argument service on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --namespace=NAMESPACE
          The name of the namespace for the service.

          To set the namespace attribute:
          + provide the argument service on the command line with a fully
            specified name;
          + provide the argument --namespace on the command line.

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

        $ gcloud alpha service-directory services add-iam-policy-binding

        $ gcloud beta service-directory services add-iam-policy-binding
```

### gcloud service-directory services create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAMESPACE_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud service-directory services create - creates a service

SYNOPSIS
    gcloud service-directory services create
        (SERVICE : --location=LOCATION --namespace=NAMESPACE)
        [--annotations=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Creates a service.

EXAMPLES
    To create a Service Directory service, run:

        $ gcloud service-directory services create my-service \
            --namespace=NAMESPACE_ID --location=us-east1 \
            --annotations=a=b,c=d \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Service resource - The Service Directory service to create. The service id
     must be 1-63 characters long and match the regular expression
     [a-z](?:[-a-z0-9]{0,61}[a-z0-9])? which means the first character must be
     a lowercase letter, and all following characters must be a dash, lowercase
     letter, or digit, except the last character, which cannot be a dash. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument service on the command line with a fully
        specified name;
      * set the property core/project.

     This must be specified.

       SERVICE
          ID of the service or fully qualified identifier for the service.

          To set the service attribute:
          + provide the argument service on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The name of the region for the service.

          To set the location attribute:
          + provide the argument service on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --namespace=NAMESPACE
          The name of the namespace for the service.

          To set the namespace attribute:
          + provide the argument service on the command line with a fully
            specified name;
          + provide the argument --namespace on the command line.

FLAGS
     --annotations=[KEY=VALUE,...]
        Annotations for the service.

        Annotations take the form of key/value string pairs. Keys are composed
        of an optional prefix and a name segment, separated by a slash(/).
        Prefixes and names must be composed of alphanumeric characters, dashes,
        and dots. Names may also use underscores. There are no character
        restrictions on what may go into the value of an annotation. The entire
        dictionary is limited to 2000 characters, spread across all key-value
        pairs.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha service-directory services create

        $ gcloud beta service-directory services create
```

### gcloud service-directory services delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAMESPACE_ID`, `SERVICE_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud service-directory services delete - deletes a service

SYNOPSIS
    gcloud service-directory services delete
        (SERVICE : --location=LOCATION --namespace=NAMESPACE)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Deletes a service.

EXAMPLES
    To delete a Service Directory service, run:

        $ gcloud service-directory services delete SERVICE_ID \
            --namespace=NAMESPACE_ID --location=us-east1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Service resource - The Service Directory service to delete. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument service on the command line with a fully
        specified name;
      * set the property core/project.

     This must be specified.

       SERVICE
          ID of the service or fully qualified identifier for the service.

          To set the service attribute:
          + provide the argument service on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The name of the region for the service.

          To set the location attribute:
          + provide the argument service on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --namespace=NAMESPACE
          The name of the namespace for the service.

          To set the namespace attribute:
          + provide the argument service on the command line with a fully
            specified name;
          + provide the argument --namespace on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha service-directory services delete

        $ gcloud beta service-directory services delete
```

### gcloud service-directory services describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAMESPACE_ID`, `SERVICE_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud service-directory services describe - describes a service

SYNOPSIS
    gcloud service-directory services describe
        (SERVICE : --location=LOCATION --namespace=NAMESPACE)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describes a service.

EXAMPLES
    To describe a Service Directory service, run:

        $ gcloud service-directory services describe SERVICE_ID \
            --namespace=NAMESPACE_ID --location=us-east1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Service resource - The Service Directory service to describe. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument service on the command line with a fully
        specified name;
      * set the property core/project.

     This must be specified.

       SERVICE
          ID of the service or fully qualified identifier for the service.

          To set the service attribute:
          + provide the argument service on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The name of the region for the service.

          To set the location attribute:
          + provide the argument service on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --namespace=NAMESPACE
          The name of the namespace for the service.

          To set the namespace attribute:
          + provide the argument service on the command line with a fully
            specified name;
          + provide the argument --namespace on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha service-directory services describe

        $ gcloud beta service-directory services describe
```

### gcloud service-directory services get-iam-policy

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the `get-iam-policy` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAMESPACE_ID`, `SERVICE_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud service-directory services get-iam-policy - gets IAM policy for a
        service

SYNOPSIS
    gcloud service-directory services get-iam-policy
        (SERVICE : --location=LOCATION --namespace=NAMESPACE)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Gets IAM policy for a service.

EXAMPLES
    To get an IAM policy to a Service Directory service, run:

        $ gcloud service-directory services get-iam-policy SERVICE_ID \
            --namespace=NAMESPACE_ID --location=us-east1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Service resource - The Service Directory service for which to get IAM
     policy. The arguments in this group can be used to specify the attributes
     of this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument service on the command line with a fully
        specified name;
      * set the property core/project.

     This must be specified.

       SERVICE
          ID of the service or fully qualified identifier for the service.

          To set the service attribute:
          + provide the argument service on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The name of the region for the service.

          To set the location attribute:
          + provide the argument service on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --namespace=NAMESPACE
          The name of the namespace for the service.

          To set the namespace attribute:
          + provide the argument service on the command line with a fully
            specified name;
          + provide the argument --namespace on the command line.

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

        $ gcloud alpha service-directory services get-iam-policy

        $ gcloud beta service-directory services get-iam-policy
```

### gcloud service-directory services list

```text
NAME
    gcloud service-directory services list - lists services

SYNOPSIS
    gcloud service-directory services list
        (--namespace=NAMESPACE : --location=LOCATION) [--filter=EXPRESSION]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Lists services.

EXAMPLES
    To list Service Directory services, run:

        $ gcloud service-directory services list --namespace=my-namespace \
            --location=us-east1

REQUIRED FLAGS
     Namespace resource - The Service Directory namespace to list. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --namespace on the command line with a fully
        specified name;
      * set the property core/project.

     This must be specified.

       --namespace=NAMESPACE
          ID of the namespace or fully qualified identifier for the namespace.

          To set the namespace attribute:
          + provide the argument --namespace on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          The name of the region for the namespace.

          To set the location attribute:
          + provide the argument --namespace on the command line with a fully
            specified name;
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

        $ gcloud alpha service-directory services list

        $ gcloud beta service-directory services list
```

### gcloud service-directory services remove-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains, use the `ROLE_ID` placeholder, also in their descriptions, for role IDs that are not in the IAM roles reference (Notes) and name the existing resources with placeholders (`NAMESPACE_ID`, `SERVICE_ID`), also in their descriptions; the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud service-directory services remove-iam-policy-binding - removes IAM
        policy binding from a service

SYNOPSIS
    gcloud service-directory services remove-iam-policy-binding
        (SERVICE : --location=LOCATION --namespace=NAMESPACE)
        --member=PRINCIPAL --role=ROLE [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Removes IAM policy binding from a service.

EXAMPLES
    To remove an IAM policy binding to a Service Directory service, run:

        $ gcloud service-directory services remove-iam-policy-binding \
            SERVICE_ID --namespace=NAMESPACE_ID --location=us-east1 \
            --role=ROLE_ID --member=user:PRINCIPAL_EMAIL \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Service resource - The Service Directory service to remove IAM policy
     binding from. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument service on the command line with a fully
        specified name;
      * set the property core/project.

     This must be specified.

       SERVICE
          ID of the service or fully qualified identifier for the service.

          To set the service attribute:
          + provide the argument service on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The name of the region for the service.

          To set the location attribute:
          + provide the argument service on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --namespace=NAMESPACE
          The name of the namespace for the service.

          To set the namespace attribute:
          + provide the argument service on the command line with a fully
            specified name;
          + provide the argument --namespace on the command line.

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

        $ gcloud alpha service-directory services remove-iam-policy-binding

        $ gcloud beta service-directory services remove-iam-policy-binding
```

### gcloud service-directory services resolve

Adapted (not in the official docs): in this help text, the `resolve` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAMESPACE_ID`, `SERVICE_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud service-directory services resolve - resolves a service

SYNOPSIS
    gcloud service-directory services resolve
        (SERVICE : --location=LOCATION --namespace=NAMESPACE)
        [--endpoint-filter=ENDPOINT_FILTER] [--max-endpoints=MAX_ENDPOINTS]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Resolves a service.

EXAMPLES
    To resolve Service Directory services, run:

        $ gcloud service-directory services resolve SERVICE_ID \
            --namespace=NAMESPACE_ID --location=us-east1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Service resource - The Service Directory service to resolve. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument service on the command line with a fully
        specified name;
      * set the property core/project.

     This must be specified.

       SERVICE
          ID of the service or fully qualified identifier for the service.

          To set the service attribute:
          + provide the argument service on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The name of the region for the service.

          To set the location attribute:
          + provide the argument service on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --namespace=NAMESPACE
          The name of the namespace for the service.

          To set the namespace attribute:
          + provide the argument service on the command line with a fully
            specified name;
          + provide the argument --namespace on the command line.

FLAGS
     --endpoint-filter=ENDPOINT_FILTER
        Apply a Boolean filter EXPRESSION to each endpoint in the service. If
        the expression evaluates True, then that endpoint is listed.

     --max-endpoints=MAX_ENDPOINTS
        Maximum number of endpoints to return.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha service-directory services resolve

        $ gcloud beta service-directory services resolve
```

### gcloud service-directory services set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud service-directory services set-iam-policy - sets IAM policy for a
        service

SYNOPSIS
    gcloud service-directory services set-iam-policy
        (SERVICE : --location=LOCATION --namespace=NAMESPACE) POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Sets IAM policy for a service.

POSITIONAL ARGUMENTS
     Service resource - The Service Directory service to add IAM policy binding
     to. The arguments in this group can be used to specify the attributes of
     this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument service on the command line with a fully
        specified name;
      * set the property core/project.

     This must be specified.

       SERVICE
          ID of the service or fully qualified identifier for the service.

          To set the service attribute:
          + provide the argument service on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The name of the region for the service.

          To set the location attribute:
          + provide the argument service on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --namespace=NAMESPACE
          The name of the namespace for the service.

          To set the namespace attribute:
          + provide the argument service on the command line with a fully
            specified name;
          + provide the argument --namespace on the command line.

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

        $ gcloud alpha service-directory services set-iam-policy

        $ gcloud beta service-directory services set-iam-policy
```

Adapted (not in the official docs): read-only example in place of the removed `set-iam-policy` example; it shows the current IAM policy of the same resource and changes nothing (see Notes).

```bash
gcloud service-directory services get-iam-policy SERVICE_ID \
    --namespace=NAMESPACE_ID \
    --location=us-east1 \
    --project=PROJECT_ID
```

### gcloud service-directory services update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAMESPACE_ID`, `SERVICE_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud service-directory services update - updates a service

SYNOPSIS
    gcloud service-directory services update
        (SERVICE : --location=LOCATION --namespace=NAMESPACE)
        [--annotations=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Updates a service.

EXAMPLES
    To update a Service Directory service, run:

        $ gcloud service-directory services update SERVICE_ID \
            --namespace=NAMESPACE_ID --location=us-east1 \
            --annotations=a=b,c=d \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Service resource - The Service Directory service to update. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument service on the command line with a fully
        specified name;
      * set the property core/project.

     This must be specified.

       SERVICE
          ID of the service or fully qualified identifier for the service.

          To set the service attribute:
          + provide the argument service on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The name of the region for the service.

          To set the location attribute:
          + provide the argument service on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --namespace=NAMESPACE
          The name of the namespace for the service.

          To set the namespace attribute:
          + provide the argument service on the command line with a fully
            specified name;
          + provide the argument --namespace on the command line.

FLAGS
     --annotations=[KEY=VALUE,...]
        Annotations for the service.

        Annotations take the form of key/value string pairs. Keys are composed
        of an optional prefix and a name segment, separated by a slash(/).
        Prefixes and names must be composed of alphanumeric characters, dashes,
        and dots. Names may also use underscores. There are no character
        restrictions on what may go into the value of an annotation. The entire
        dictionary is limited to 2000 characters, spread across all key-value
        pairs.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha service-directory services update

        $ gcloud beta service-directory services update
```

### gcloud beta service-directory services add-iam-policy-binding

```text
NAME
    gcloud beta service-directory services add-iam-policy-binding - adds IAM
        policy binding to a service

SYNOPSIS
    gcloud beta service-directory services add-iam-policy-binding
        (SERVICE : --location=LOCATION --namespace=NAMESPACE)
        --member=PRINCIPAL --role=ROLE [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta service-directory services create

```text
NAME
    gcloud beta service-directory services create - creates a service

SYNOPSIS
    gcloud beta service-directory services create
        (SERVICE : --location=LOCATION --namespace=NAMESPACE)
        [--metadata=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta service-directory services delete

```text
NAME
    gcloud beta service-directory services delete - deletes a service

SYNOPSIS
    gcloud beta service-directory services delete
        (SERVICE : --location=LOCATION --namespace=NAMESPACE)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta service-directory services describe

```text
NAME
    gcloud beta service-directory services describe - describes a service

SYNOPSIS
    gcloud beta service-directory services describe
        (SERVICE : --location=LOCATION --namespace=NAMESPACE)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta service-directory services get-iam-policy

```text
NAME
    gcloud beta service-directory services get-iam-policy - gets IAM policy for
        a service

SYNOPSIS
    gcloud beta service-directory services get-iam-policy
        (SERVICE : --location=LOCATION --namespace=NAMESPACE)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta service-directory services list

```text
NAME
    gcloud beta service-directory services list - lists services

SYNOPSIS
    gcloud beta service-directory services list
        (--namespace=NAMESPACE : --location=LOCATION) [--filter=EXPRESSION]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta service-directory services remove-iam-policy-binding

```text
NAME
    gcloud beta service-directory services remove-iam-policy-binding - removes
        IAM policy binding from a service

SYNOPSIS
    gcloud beta service-directory services remove-iam-policy-binding
        (SERVICE : --location=LOCATION --namespace=NAMESPACE)
        --member=PRINCIPAL --role=ROLE [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta service-directory services resolve

```text
NAME
    gcloud beta service-directory services resolve - resolves a service

SYNOPSIS
    gcloud beta service-directory services resolve
        (SERVICE : --location=LOCATION --namespace=NAMESPACE)
        [--endpoint-filter=ENDPOINT_FILTER] [--max-endpoints=MAX_ENDPOINTS]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta service-directory services set-iam-policy

```text
NAME
    gcloud beta service-directory services set-iam-policy - sets IAM policy for
        a service

SYNOPSIS
    gcloud beta service-directory services set-iam-policy
        (SERVICE : --location=LOCATION --namespace=NAMESPACE) POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta service-directory services update

```text
NAME
    gcloud beta service-directory services update - updates a service

SYNOPSIS
    gcloud beta service-directory services update
        (SERVICE : --location=LOCATION --namespace=NAMESPACE)
        [--metadata=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha service-directory services add-iam-policy-binding

```text
NAME
    gcloud alpha service-directory services add-iam-policy-binding - adds IAM
        policy binding to a service

SYNOPSIS
    gcloud alpha service-directory services add-iam-policy-binding
        (SERVICE : --location=LOCATION --namespace=NAMESPACE)
        --member=PRINCIPAL --role=ROLE [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha service-directory services create

```text
NAME
    gcloud alpha service-directory services create - creates a service

SYNOPSIS
    gcloud alpha service-directory services create
        (SERVICE : --location=LOCATION --namespace=NAMESPACE)
        [--metadata=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha service-directory services delete

```text
NAME
    gcloud alpha service-directory services delete - deletes a service

SYNOPSIS
    gcloud alpha service-directory services delete
        (SERVICE : --location=LOCATION --namespace=NAMESPACE)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha service-directory services describe

```text
NAME
    gcloud alpha service-directory services describe - describes a service

SYNOPSIS
    gcloud alpha service-directory services describe
        (SERVICE : --location=LOCATION --namespace=NAMESPACE)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha service-directory services get-iam-policy

```text
NAME
    gcloud alpha service-directory services get-iam-policy - gets IAM policy
        for a service

SYNOPSIS
    gcloud alpha service-directory services get-iam-policy
        (SERVICE : --location=LOCATION --namespace=NAMESPACE)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha service-directory services list

```text
NAME
    gcloud alpha service-directory services list - lists services

SYNOPSIS
    gcloud alpha service-directory services list
        (--namespace=NAMESPACE : --location=LOCATION) [--filter=EXPRESSION]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha service-directory services remove-iam-policy-binding

```text
NAME
    gcloud alpha service-directory services remove-iam-policy-binding - removes
        IAM policy binding from a service

SYNOPSIS
    gcloud alpha service-directory services remove-iam-policy-binding
        (SERVICE : --location=LOCATION --namespace=NAMESPACE)
        --member=PRINCIPAL --role=ROLE [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha service-directory services resolve

```text
NAME
    gcloud alpha service-directory services resolve - resolves a service

SYNOPSIS
    gcloud alpha service-directory services resolve
        (SERVICE : --location=LOCATION --namespace=NAMESPACE)
        [--endpoint-filter=ENDPOINT_FILTER] [--max-endpoints=MAX_ENDPOINTS]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha service-directory services set-iam-policy

```text
NAME
    gcloud alpha service-directory services set-iam-policy - sets IAM policy
        for a service

SYNOPSIS
    gcloud alpha service-directory services set-iam-policy
        (SERVICE : --location=LOCATION --namespace=NAMESPACE) POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha service-directory services update

```text
NAME
    gcloud alpha service-directory services update - updates a service

SYNOPSIS
    gcloud alpha service-directory services update
        (SERVICE : --location=LOCATION --namespace=NAMESPACE)
        [--metadata=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud service-directory services add-iam-policy-binding` | `SERVICE` | POSITIONAL ARGUMENTS | ID of the service or fully qualified identifier for the service. |
| `gcloud service-directory services add-iam-policy-binding` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The name of the region for the service. |
| `gcloud service-directory services add-iam-policy-binding` | `--namespace=NAMESPACE` | POSITIONAL ARGUMENTS | The name of the namespace for the service. |
| `gcloud service-directory services add-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to add the binding for. |
| `gcloud service-directory services add-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | Role name to assign to the principal. |
| `gcloud service-directory services create` | `SERVICE` | POSITIONAL ARGUMENTS | ID of the service or fully qualified identifier for the service. |
| `gcloud service-directory services create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The name of the region for the service. |
| `gcloud service-directory services create` | `--namespace=NAMESPACE` | POSITIONAL ARGUMENTS | The name of the namespace for the service. |
| `gcloud service-directory services create` | `--annotations=[KEY=VALUE,...]` | FLAGS | Annotations for the service. |
| `gcloud service-directory services delete` | `SERVICE` | POSITIONAL ARGUMENTS | ID of the service or fully qualified identifier for the service. |
| `gcloud service-directory services delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The name of the region for the service. |
| `gcloud service-directory services delete` | `--namespace=NAMESPACE` | POSITIONAL ARGUMENTS | The name of the namespace for the service. |
| `gcloud service-directory services describe` | `SERVICE` | POSITIONAL ARGUMENTS | ID of the service or fully qualified identifier for the service. |
| `gcloud service-directory services describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The name of the region for the service. |
| `gcloud service-directory services describe` | `--namespace=NAMESPACE` | POSITIONAL ARGUMENTS | The name of the namespace for the service. |
| `gcloud service-directory services get-iam-policy` | `SERVICE` | POSITIONAL ARGUMENTS | ID of the service or fully qualified identifier for the service. |
| `gcloud service-directory services get-iam-policy` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The name of the region for the service. |
| `gcloud service-directory services get-iam-policy` | `--namespace=NAMESPACE` | POSITIONAL ARGUMENTS | The name of the namespace for the service. |
| `gcloud service-directory services get-iam-policy` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud service-directory services get-iam-policy` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud service-directory services get-iam-policy` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud service-directory services get-iam-policy` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud service-directory services list` | `--namespace=NAMESPACE` | REQUIRED FLAGS | ID of the namespace or fully qualified identifier for the namespace. |
| `gcloud service-directory services list` | `--location=LOCATION` | REQUIRED FLAGS | The name of the region for the namespace. |
| `gcloud service-directory services list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud service-directory services list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud service-directory services list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud service-directory services remove-iam-policy-binding` | `SERVICE` | POSITIONAL ARGUMENTS | ID of the service or fully qualified identifier for the service. |
| `gcloud service-directory services remove-iam-policy-binding` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The name of the region for the service. |
| `gcloud service-directory services remove-iam-policy-binding` | `--namespace=NAMESPACE` | POSITIONAL ARGUMENTS | The name of the namespace for the service. |
| `gcloud service-directory services remove-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to remove the binding for. |
| `gcloud service-directory services remove-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | The role to remove the principal from. |
| `gcloud service-directory services resolve` | `SERVICE` | POSITIONAL ARGUMENTS | ID of the service or fully qualified identifier for the service. |
| `gcloud service-directory services resolve` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The name of the region for the service. |
| `gcloud service-directory services resolve` | `--namespace=NAMESPACE` | POSITIONAL ARGUMENTS | The name of the namespace for the service. |
| `gcloud service-directory services resolve` | `--endpoint-filter=ENDPOINT_FILTER` | FLAGS | Apply a Boolean filter EXPRESSION to each endpoint in the service. |
| `gcloud service-directory services resolve` | `--max-endpoints=MAX_ENDPOINTS` | FLAGS | Maximum number of endpoints to return. |
| `gcloud service-directory services set-iam-policy` | `SERVICE` | POSITIONAL ARGUMENTS | ID of the service or fully qualified identifier for the service. |
| `gcloud service-directory services set-iam-policy` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The name of the region for the service. |
| `gcloud service-directory services set-iam-policy` | `--namespace=NAMESPACE` | POSITIONAL ARGUMENTS | The name of the namespace for the service. |
| `gcloud service-directory services set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |
| `gcloud service-directory services update` | `SERVICE` | POSITIONAL ARGUMENTS | ID of the service or fully qualified identifier for the service. |
| `gcloud service-directory services update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The name of the region for the service. |
| `gcloud service-directory services update` | `--namespace=NAMESPACE` | POSITIONAL ARGUMENTS | The name of the namespace for the service. |
| `gcloud service-directory services update` | `--annotations=[KEY=VALUE,...]` | FLAGS | Annotations for the service. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (IAM policy examples): the `add-iam-policy-binding` / `remove-iam-policy-binding` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and a same-named resource in another project could get the binding changed; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name). Existing resources that these examples name with fixed names (such as `my-auth-provider`) are written as placeholders (`NAMESPACE_ID`, `SERVICE_ID`), also in their descriptions.
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.
- Role ID: `gcloud help` writes `roles/owner` in the example and its description, but it is not listed in the IAM roles reference pages of the gcp-* skills (generated from the roles-permissions pages retrieved 2026-11-14), so this page uses the `ROLE_ID` placeholder in both (Adapted); replace it with the ID of the role to grant or to remove.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `resolve` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`NAMESPACE_ID`, `SERVICE_ID`), also in their descriptions.
- Corrected from the official docs (IAM policy examples): the `get-iam-policy` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `test-user@gmail.com`, `test123@example.domain.com`, `domain:example.domain.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `test-user@example.com` for `test-user@gmail.com`, `SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com` for `test123@example.domain.com`, `domain:example.com` for `domain:example.domain.com`.
- Corrected from the official docs (IAM policy examples): the IAM examples in `gcloud help` use `foo@gmail.com`, an address on a real email domain rather than a reserved example domain, so running them unchanged `add-iam-policy-binding` would grant the role to the account if it exists and `remove-iam-policy-binding` would remove a matching existing binding, revoking the account's access; the examples here use `PRINCIPAL_EMAIL` for `foo@gmail.com` (replace it with the principal you have approval to change).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` / `get-iam-policy` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/service-directory/services (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
