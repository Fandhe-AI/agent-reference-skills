---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/os-config/os-policy-assignments
---

# gcloud compute os-config os-policy-assignments

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute os-config os-policy-assignments create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute os-config os-policy-assignments create - create an OS policy
        assignment

SYNOPSIS
    gcloud compute os-config os-policy-assignments create
        (OS_POLICY_ASSIGNMENT : --location=LOCATION) --file=FILE [--async]
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create an OS policy assignment

EXAMPLES
    To create an OS policy assignment my-assignment in PROJECT_ID and location
    us-central1-a with config file /path/to/file/config.yaml, run:

        $ gcloud compute os-config os-policy-assignments create \
            my-assignment --project=PROJECT_ID --location=us-central1-a \
            --file=/path/to/file/config.yaml

POSITIONAL ARGUMENTS
     OS policy assignment resource - Unique ID or fully qualified resource
     identifier for the OS policy assignment to create. A short ID consists of
     lowercase letters, numbers, and hyphens (for example,
     my-policy-assignment). A fully qualified identifier is structured as a
     complete resource path (for example,
     projects/my-project/locations/us-central1-a/osPolicyAssignments/my-policy-assignment).
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument os_policy_assignment on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       OS_POLICY_ASSIGNMENT
          ID of the OS policy assignment or fully qualified identifier for the
          OS policy assignment.

          To set the os_policy_assignment attribute:
          + provide the argument os_policy_assignment on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the OS policy assignment.

          To set the location attribute:
          + provide the argument os_policy_assignment on the command line
            with a fully specified name;
          + provide the argument --location on the command line;
          + set the property compute/zone.

REQUIRED FLAGS
     --file=FILE
        Absolute path to the OS policy assignment file on your local client.
        File must be in either JSON or YAML format. This file defines the OS
        policies that you want to apply to your VMs, the target VMs that you
        want to apply the policies to, and the rollout rate at which to apply
        the OS policies. For more information about this resource and sample OS
        policy assignment files, see
        https://cloud.google.com/compute/docs/os-configuration-management/working-with-os-policies#os-policy-assignment.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the osconfig/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/compute/docs/osconfig/rest

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    This variant is also available:

        $ gcloud alpha compute os-config os-policy-assignments create
```

### gcloud compute os-config os-policy-assignments delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`OS_POLICY_ASSIGNMENT_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute os-config os-policy-assignments delete - delete an OS policy
        assignment

SYNOPSIS
    gcloud compute os-config os-policy-assignments delete
        (OS_POLICY_ASSIGNMENT : --location=LOCATION) [--async]
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete an OS policy assignment

EXAMPLES
    To delete an OS policy OS_POLICY_ASSIGNMENT_ID in location us-central1-a:

        $ gcloud compute os-config os-policy-assignments delete \
            OS_POLICY_ASSIGNMENT_ID --location=us-central1-a \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     OS policy assignment resource - Unique ID or fully qualified resource
     identifier of the OS policy assignment to delete. The identifier can be
     specified as a simple string representing the short name (for example,
     policy-assignment-1) or as a complete hierarchical resource path (for
     example,
     projects/my-project/locations/us-central1-a/osPolicyAssignments/policy-assignment-1).
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument os_policy_assignment on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       OS_POLICY_ASSIGNMENT
          ID of the OS policy assignment or fully qualified identifier for the
          OS policy assignment.

          To set the os_policy_assignment attribute:
          + provide the argument os_policy_assignment on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the OS policy assignment.

          To set the location attribute:
          + provide the argument os_policy_assignment on the command line
            with a fully specified name;
          + provide the argument --location on the command line;
          + set the property compute/zone.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the osconfig/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/compute/docs/osconfig/rest

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    This variant is also available:

        $ gcloud alpha compute os-config os-policy-assignments delete
```

### gcloud compute os-config os-policy-assignments describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`OS_POLICY_ASSIGNMENT_ID`), also in its description, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute os-config os-policy-assignments describe - describe an OS
        policy assignment

SYNOPSIS
    gcloud compute os-config os-policy-assignments describe
        (OS_POLICY_ASSIGNMENT : --location=LOCATION)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe an OS policy assignment

EXAMPLES
    To describe an OS policy OS_POLICY_ASSIGNMENT_ID in location us-central1-a:

        $ gcloud compute os-config os-policy-assignments describe \
            OS_POLICY_ASSIGNMENT_ID --location=us-central1-a \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     OS policy assignment resource - ID or fully qualified resource identifier
     of the OS policy assignment to describe. Acceptable formats include a
     simple string ID (such as my-policy-assignment) or a complete resource
     path (such as
     projects/my-project/locations/us-central1-a/osPolicyAssignments/my-policy-assignment).
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument os_policy_assignment on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       OS_POLICY_ASSIGNMENT
          ID of the OS policy assignment or fully qualified identifier for the
          OS policy assignment.

          To set the os_policy_assignment attribute:
          + provide the argument os_policy_assignment on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the OS policy assignment.

          To set the location attribute:
          + provide the argument os_policy_assignment on the command line
            with a fully specified name;
          + provide the argument --location on the command line;
          + set the property compute/zone.

FLAGS
     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the osconfig/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/compute/docs/osconfig/rest

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    This variant is also available:

        $ gcloud alpha compute os-config os-policy-assignments describe
```

### gcloud compute os-config os-policy-assignments list

```text
NAME
    gcloud compute os-config os-policy-assignments list - list OS policy
        assignments for a specified location

SYNOPSIS
    gcloud compute os-config os-policy-assignments list
        [--endpoint-mode=ENDPOINT_MODE] [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List OS policy assignments.

EXAMPLES
    To list the OS policy assignments in my-project and location us-central1-a,
    run:

        $ gcloud compute os-config os-policy-assignments list \
            --project=my-project --location=us-central1-a

FLAGS
     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

     Location resource - Location of the OS policy assignment to query. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * set the property compute/zone with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line;
        * set the property compute/zone.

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
    This command uses the osconfig/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/compute/docs/osconfig/rest

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    This variant is also available:

        $ gcloud alpha compute os-config os-policy-assignments list
```

### gcloud compute os-config os-policy-assignments list-revisions

```text
NAME
    gcloud compute os-config os-policy-assignments list-revisions - list the
        revisions of an OS policy assignment

SYNOPSIS
    gcloud compute os-config os-policy-assignments list-revisions
        (OS_POLICY_ASSIGNMENT : --location=LOCATION)
        [--endpoint-mode=ENDPOINT_MODE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List the revisions of an OS policy assignment

EXAMPLES
    To list the revisions of an OS policy my-assignment in location
    us-central1-a:

        $ gcloud compute os-config os-policy-assignments list-revisions \
            my-assignment --location=us-central1-a

POSITIONAL ARGUMENTS
     OS policy assignment resource - Short ID or fully qualified resource
     identifier of the OS policy assignment for which to list revisions. A
     fully qualified identifier is structured as a resource path (for example,
     projects/acme-corp-prod/locations/us-central1-a/osPolicyAssignments/base-security-policy).
     If only the short ID is provided (for example, base-security-policy), the
     target project and location are inferred from the active gcloud
     configuration or must be specified using command-line flags. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument os_policy_assignment on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       OS_POLICY_ASSIGNMENT
          ID of the OS policy assignment or fully qualified identifier for the
          OS policy assignment.

          To set the os_policy_assignment attribute:
          + provide the argument os_policy_assignment on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the OS policy assignment.

          To set the location attribute:
          + provide the argument os_policy_assignment on the command line
            with a fully specified name;
          + provide the argument --location on the command line;
          + set the property compute/zone.

FLAGS
     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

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
    This command uses the osconfig/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/compute/docs/osconfig/rest

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    This variant is also available:

        $ gcloud alpha compute os-config os-policy-assignments list-revisions
```

### gcloud compute os-config os-policy-assignments operations cancel

Adapted (not in the official docs): in this help text, the `cancel` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`OS_POLICY_ASSIGNMENT_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute os-config os-policy-assignments operations cancel - cancel
        an OS policy assignment operation

SYNOPSIS
    gcloud compute os-config os-policy-assignments operations cancel
        (OPERATION
          : --location=LOCATION --os-policy-assignment=OS_POLICY_ASSIGNMENT)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Cancel an OS policy assignment

EXAMPLES
    To cancel a long-running operation operation-id for OS policy assignment
    OS_POLICY_ASSIGNMENT_ID in location us-central1-a:

        $ gcloud compute os-config os-policy-assignments operations cancel \
            operation-id --location=us-central1-a \
            --os-policy-assignment=OS_POLICY_ASSIGNMENT_ID \
            --project=PROJECT_ID

    Or pass the full operation name:

        $ gcloud compute os-config os-policy-assignments operations cancel \
            projects/PROJECT_ID/locations/us-central1-a/osPolicyAssignments/OS_POLICY_ASSIGNMENT_ID/operations/operation-id

POSITIONAL ARGUMENTS
     OS policy assignment operation resource - OS policy assignment data to
     describe. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument operation on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       OPERATION
          ID of the OS policy assignment operation or fully qualified
          identifier for the OS policy assignment operation.

          To set the operation attribute:
          + provide the argument operation on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the OS policy assignment operation.

          To set the location attribute:
          + provide the argument operation on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property compute/zone.

       --os-policy-assignment=OS_POLICY_ASSIGNMENT
          ID or name of the OS policy assignment associated with the operation
          to cancel. This flag provides the parent context for the target
          operation and is required if the operation argument is specified as a
          short ID rather than a fully specified resource name (for example,
          my-policy-assignment).

          To set the os-policy-assignment attribute:
          + provide the argument operation on the command line with a fully
            specified name;
          + provide the argument --os-policy-assignment on the command line.

FLAGS
     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the osconfig/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/compute/docs/osconfig/rest

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    This variant is also available:

        $ gcloud alpha compute os-config os-policy-assignments operations \
            cancel
```

### gcloud compute os-config os-policy-assignments operations describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`OS_POLICY_ASSIGNMENT_ID`), also in its description, for checking a resource before a change (give it the same project, location and ID as the change; Notes); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute os-config os-policy-assignments operations describe -
        describe an OS policy assignment operation

SYNOPSIS
    gcloud compute os-config os-policy-assignments operations describe
        (OPERATION
          : --location=LOCATION --os-policy-assignment=OS_POLICY_ASSIGNMENT)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe an OS policy assignment

EXAMPLES
    To describe an operation with`operation-id for an OS policy assignment
    OS_POLICY_ASSIGNMENT_ID in location us-central1-a, run:

        $ gcloud compute os-config os-policy-assignments operations \
            describe operation-id --location=us-central1-a \
            --os-policy-assignment=OS_POLICY_ASSIGNMENT_ID \
            --project=PROJECT_ID

    You can also describe an operation by passing the full operation name:

        $ gcloud compute os-config os-policy-assignments operations \
            describe \
            projects/PROJECT_ID/locations/us-central1-a/osPolicyAssignments/OS_POLICY_ASSIGNMENT_ID/operations/operation-id

POSITIONAL ARGUMENTS
     OS policy assignment operation resource - OS policy assignment data to
     describe. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument operation on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       OPERATION
          ID of the OS policy assignment operation or fully qualified
          identifier for the OS policy assignment operation.

          To set the operation attribute:
          + provide the argument operation on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the OS policy assignment operation.

          To set the location attribute:
          + provide the argument operation on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property compute/zone.

       --os-policy-assignment=OS_POLICY_ASSIGNMENT
          Identifier of the OS policy assignment associated with the
          long-running operation (for example, my-compliance-assignment). This
          flag is required when the positional operation argument is provided
          as a short ID rather than a fully qualified resource URI. If a fully
          qualified operation name is provided as the positional argument, the
          OS policy assignment is derived automatically and this flag does not
          need to be specified.

          To set the os-policy-assignment attribute:
          + provide the argument operation on the command line with a fully
            specified name;
          + provide the argument --os-policy-assignment on the command line.

FLAGS
     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the osconfig/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/compute/docs/osconfig/rest

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    This variant is also available:

        $ gcloud alpha compute os-config os-policy-assignments operations \
            describe
```

### gcloud compute os-config os-policy-assignments update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`OS_POLICY_ASSIGNMENT_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute os-config os-policy-assignments update - update an OS policy
        assignment

SYNOPSIS
    gcloud compute os-config os-policy-assignments update
        (OS_POLICY_ASSIGNMENT : --location=LOCATION) --file=FILE
        [--allow-missing] [--async] [--endpoint-mode=ENDPOINT_MODE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update an OS policy assignment

EXAMPLES
    To update an OS policy assignment OS_POLICY_ASSIGNMENT_ID in location us-central1-a
    with config file /path/to/file/config.yaml, run:

        $ gcloud compute os-config os-policy-assignments update \
            OS_POLICY_ASSIGNMENT_ID --location=us-central1-a \
            --file=/path/to/file/config.yaml \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     OS policy assignment resource - Unique ID or fully qualified identifier of
     the OS policy assignment to update. Provide either the short resource name
     (for example, my-assignment) or the complete hierarchical path structured
     as
     projects/my-project/locations/us-central1-a/osPolicyAssignments/my-assignment.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument os_policy_assignment on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       OS_POLICY_ASSIGNMENT
          ID of the OS policy assignment or fully qualified identifier for the
          OS policy assignment.

          To set the os_policy_assignment attribute:
          + provide the argument os_policy_assignment on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the OS policy assignment.

          To set the location attribute:
          + provide the argument os_policy_assignment on the command line
            with a fully specified name;
          + provide the argument --location on the command line;
          + set the property compute/zone.

REQUIRED FLAGS
     --file=FILE
        Absolute path to the OS policy assignment file on your local client.
        File must be in either JSON or YAML format. This file defines the OS
        policies that you want to apply to your VMs, the target VMs that you
        want to apply the policies to, and the rollout rate at which to apply
        the OS policies. For more information about this resource and sample OS
        policy assignment files, see
        https://cloud.google.com/compute/docs/os-configuration-management/working-with-os-policies#os-policy-assignment.

OPTIONAL FLAGS
     --allow-missing
        If set to true, and the OS policy assignment is not found, the new
        policy assignment resource will be created.

     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the osconfig/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/compute/docs/osconfig/rest

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    This variant is also available:

        $ gcloud alpha compute os-config os-policy-assignments update
```

### gcloud alpha compute os-config os-policy-assignments create

```text
NAME
    gcloud alpha compute os-config os-policy-assignments create - create an OS
        policy assignment

SYNOPSIS
    gcloud alpha compute os-config os-policy-assignments create
        (OS_POLICY_ASSIGNMENT : --location=LOCATION) --file=FILE [--async]
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute os-config os-policy-assignments delete

```text
NAME
    gcloud alpha compute os-config os-policy-assignments delete - delete an OS
        policy assignment

SYNOPSIS
    gcloud alpha compute os-config os-policy-assignments delete
        (OS_POLICY_ASSIGNMENT : --location=LOCATION) [--async]
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute os-config os-policy-assignments describe

```text
NAME
    gcloud alpha compute os-config os-policy-assignments describe - describe an
        OS policy assignment

SYNOPSIS
    gcloud alpha compute os-config os-policy-assignments describe
        (OS_POLICY_ASSIGNMENT : --location=LOCATION)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute os-config os-policy-assignments list

```text
NAME
    gcloud alpha compute os-config os-policy-assignments list - list OS policy
        assignments for a specified location

SYNOPSIS
    gcloud alpha compute os-config os-policy-assignments list
        [--endpoint-mode=ENDPOINT_MODE] [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute os-config os-policy-assignments list-revisions

```text
NAME
    gcloud alpha compute os-config os-policy-assignments list-revisions - list
        the revisions of an OS policy assignment

SYNOPSIS
    gcloud alpha compute os-config os-policy-assignments list-revisions
        (OS_POLICY_ASSIGNMENT : --location=LOCATION)
        [--endpoint-mode=ENDPOINT_MODE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute os-config os-policy-assignments operations cancel

```text
NAME
    gcloud alpha compute os-config os-policy-assignments operations cancel -
        cancel an OS policy assignment operation

SYNOPSIS
    gcloud alpha compute os-config os-policy-assignments operations cancel
        (OPERATION
          : --location=LOCATION --os-policy-assignment=OS_POLICY_ASSIGNMENT)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute os-config os-policy-assignments operations describe

```text
NAME
    gcloud alpha compute os-config os-policy-assignments operations describe -
        describe an OS policy assignment operation

SYNOPSIS
    gcloud alpha compute os-config os-policy-assignments operations describe
        (OPERATION
          : --location=LOCATION --os-policy-assignment=OS_POLICY_ASSIGNMENT)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute os-config os-policy-assignments update

```text
NAME
    gcloud alpha compute os-config os-policy-assignments update - update an OS
        policy assignment

SYNOPSIS
    gcloud alpha compute os-config os-policy-assignments update
        (OS_POLICY_ASSIGNMENT : --location=LOCATION) --file=FILE
        [--allow-missing] [--async] [--endpoint-mode=ENDPOINT_MODE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute os-config os-policy-assignments create` | `OS_POLICY_ASSIGNMENT` | POSITIONAL ARGUMENTS | ID of the OS policy assignment or fully qualified identifier for the OS policy assignment. |
| `gcloud compute os-config os-policy-assignments create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the OS policy assignment. |
| `gcloud compute os-config os-policy-assignments create` | `--file=FILE` | REQUIRED FLAGS | Absolute path to the OS policy assignment file on your local client. |
| `gcloud compute os-config os-policy-assignments create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud compute os-config os-policy-assignments create` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |
| `gcloud compute os-config os-policy-assignments delete` | `OS_POLICY_ASSIGNMENT` | POSITIONAL ARGUMENTS | ID of the OS policy assignment or fully qualified identifier for the OS policy assignment. |
| `gcloud compute os-config os-policy-assignments delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the OS policy assignment. |
| `gcloud compute os-config os-policy-assignments delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud compute os-config os-policy-assignments delete` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud compute os-config os-policy-assignments describe` | `OS_POLICY_ASSIGNMENT` | POSITIONAL ARGUMENTS | ID of the OS policy assignment or fully qualified identifier for the OS policy assignment. |
| `gcloud compute os-config os-policy-assignments describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the OS policy assignment. |
| `gcloud compute os-config os-policy-assignments describe` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud compute os-config os-policy-assignments list` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud compute os-config os-policy-assignments list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud compute os-config os-policy-assignments list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute os-config os-policy-assignments list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compute os-config os-policy-assignments list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute os-config os-policy-assignments list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compute os-config os-policy-assignments list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud compute os-config os-policy-assignments list-revisions` | `OS_POLICY_ASSIGNMENT` | POSITIONAL ARGUMENTS | ID of the OS policy assignment or fully qualified identifier for the OS policy assignment. |
| `gcloud compute os-config os-policy-assignments list-revisions` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the OS policy assignment. |
| `gcloud compute os-config os-policy-assignments list-revisions` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud compute os-config os-policy-assignments list-revisions` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute os-config os-policy-assignments list-revisions` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compute os-config os-policy-assignments list-revisions` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute os-config os-policy-assignments list-revisions` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compute os-config os-policy-assignments list-revisions` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud compute os-config os-policy-assignments operations cancel` | `OPERATION` | POSITIONAL ARGUMENTS | ID of the OS policy assignment operation or fully qualified identifier for the OS policy assignment operation. |
| `gcloud compute os-config os-policy-assignments operations cancel` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the OS policy assignment operation. |
| `gcloud compute os-config os-policy-assignments operations cancel` | `--os-policy-assignment=OS_POLICY_ASSIGNMENT` | POSITIONAL ARGUMENTS | ID or name of the OS policy assignment associated with the operation to cancel. |
| `gcloud compute os-config os-policy-assignments operations cancel` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud compute os-config os-policy-assignments operations describe` | `OPERATION` | POSITIONAL ARGUMENTS | ID of the OS policy assignment operation or fully qualified identifier for the OS policy assignment operation. |
| `gcloud compute os-config os-policy-assignments operations describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the OS policy assignment operation. |
| `gcloud compute os-config os-policy-assignments operations describe` | `--os-policy-assignment=OS_POLICY_ASSIGNMENT` | POSITIONAL ARGUMENTS | Identifier of the OS policy assignment associated with the long-running operation (for example, my-compliance-assignment). |
| `gcloud compute os-config os-policy-assignments operations describe` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud compute os-config os-policy-assignments update` | `OS_POLICY_ASSIGNMENT` | POSITIONAL ARGUMENTS | ID of the OS policy assignment or fully qualified identifier for the OS policy assignment. |
| `gcloud compute os-config os-policy-assignments update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the OS policy assignment. |
| `gcloud compute os-config os-policy-assignments update` | `--file=FILE` | REQUIRED FLAGS | Absolute path to the OS policy assignment file on your local client. |
| `gcloud compute os-config os-policy-assignments update` | `--allow-missing` | OPTIONAL FLAGS | If set to true, and the OS policy assignment is not found, the new policy assignment resource will be created. |
| `gcloud compute os-config os-policy-assignments update` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud compute os-config os-policy-assignments update` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `cancel` / `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`OS_POLICY_ASSIGNMENT_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/os-config/os-policy-assignments (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
