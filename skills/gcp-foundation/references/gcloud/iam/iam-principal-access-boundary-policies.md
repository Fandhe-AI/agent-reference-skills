---
source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/principal-access-boundary-policies
---

# gcloud iam principal-access-boundary-policies

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud iam principal-access-boundary-policies create

Adapted (not in the official docs): in this help text, the `create` example names the existing resources with placeholders (`ORGANIZATION_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iam principal-access-boundary-policies create - create
        PrincipalAccessBoundaryPolicy instance

SYNOPSIS
    gcloud iam principal-access-boundary-policies create
        (PRINCIPAL_ACCESS_BOUNDARY_POLICY
          : --location=LOCATION --organization=ORGANIZATION)
        [--annotations=[ANNOTATIONS,...]] [--async]
        [--display-name=DISPLAY_NAME] [--etag=ETAG]
        [[--details-rules=[description=DESCRIPTION],
          [effect=EFFECT],[resources=RESOURCES]
          : --details-enforcement-version=DETAILS_ENFORCEMENT_VERSION]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create PrincipalAccessBoundaryPolicy instance.

EXAMPLES
    To create a policy instance called my-policy, run:

        $ gcloud iam principal-access-boundary-policies create my-policy \
            --organization=ORGANIZATION_ID --location=global

POSITIONAL ARGUMENTS
     PrincipalAccessBoundaryPolicy resource - Identifier. The resource name of
     the principal access boundary policy.

     The following format is supported:
     organizations/{organization_id}/locations/{location}/principalAccessBoundaryPolicies/{policy_id}
     The arguments in this group can be used to specify the attributes of this
     resource.

     This must be specified.

       PRINCIPAL_ACCESS_BOUNDARY_POLICY
          ID of the principalAccessBoundaryPolicy or fully qualified identifier
          for the principalAccessBoundaryPolicy.

          To set the principal_access_boundary_policy attribute:
          + provide the argument principal_access_boundary_policy on the
            command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the principalAccessBoundaryPolicy resource.

          To set the location attribute:
          + provide the argument principal_access_boundary_policy on the
            command line with a fully specified name;
          + provide the argument --location on the command line.

       --organization=ORGANIZATION
          The organization id of the principalAccessBoundaryPolicy resource.

          To set the organization attribute:
          + provide the argument principal_access_boundary_policy on the
            command line with a fully specified name;
          + provide the argument --organization on the command line.

FLAGS
     --annotations=[ANNOTATIONS,...]
        User defined annotations. See https://google.aip.dev/148#annotations
        for more details such as format and size limitations.

         KEY
            Sets KEY value.

         VALUE
            Sets VALUE value.

        Shorthand Example:

            --annotations=string=string

        JSON Example:

            --annotations='{"string": "string"}'

        File Example:

            --annotations=path_to_file.(yaml|json)

     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --display-name=DISPLAY_NAME
        The description of the principal access boundary policy. Must be less
        than or equal to 63 characters.

     --etag=ETAG
        The etag for the principal access boundary. If this is provided on
        update, it must match the server's etag.

     Principal access boundary policy details

     --details-rules=[description=DESCRIPTION],[effect=EFFECT],[resources=RESOURCES]
        Required, A list of principal access boundary policy rules. The number
        of rules in a policy is limited to 500.

         description
            The description of the principal access boundary policy rule. Must
            be less than or equal to 256 characters.

         effect
            The access relationship of principals to the resources in this
            rule.

         resources
            A list of Resource Manager resources. If a resource is listed in
            the rule, then the rule applies for that resource and its
            descendants. The number of resources in a policy is limited to 500
            across all rules in the policy.

            The following resource types are supported:

            + Organizations, such as
              //cloudresourcemanager.googleapis.com/organizations/123.
            + Folders, such as
              //cloudresourcemanager.googleapis.com/folders/123.
            + Projects, such as
              //cloudresourcemanager.googleapis.com/projects/123 or
              //cloudresourcemanager.googleapis.com/projects/my-project-id.

        Shorthand Example:

            --details-rules=description=string,effect=string,resources=[string] --details-rules=description=string,effect=string,resources=[string]

        JSON Example:

            --details-rules='[{"description": "string", "effect": "string", "resources": ["string"]}]'

        File Example:

            --details-rules=path_to_file.(yaml|json)

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --details-enforcement-version=DETAILS_ENFORCEMENT_VERSION
        The version number (for example, 1 or latest) that indicates which
        permissions are able to be blocked by the policy. If empty, the PAB
        policy version will be set to the most recent version number at the
        time of the policy's creation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the iam/v3 API. The full documentation for this API can
    be found at: https://cloud.google.com/iam/

NOTES
    This variant is also available:

        $ gcloud beta iam principal-access-boundary-policies create
```

### gcloud iam principal-access-boundary-policies delete

Adapted (not in the official docs): in this help text, the `delete` example names the existing resources with placeholders (`ORGANIZATION_ID`, `PRINCIPAL_ACCESS_BOUNDARY_POLICY_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iam principal-access-boundary-policies delete - delete
        PrincipalAccessBoundaryPolicy instance

SYNOPSIS
    gcloud iam principal-access-boundary-policies delete
        (PRINCIPAL_ACCESS_BOUNDARY_POLICY
          : --location=LOCATION --organization=ORGANIZATION) [--async]
        [--etag=ETAG] [--force] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete PrincipalAccessBoundaryPolicy instance.

EXAMPLES
    To delete PRINCIPAL_ACCESS_BOUNDARY_POLICY_ID instance in organization ORGANIZATION_ID, run:

        $ gcloud iam principal-access-boundary-policies delete PRINCIPAL_ACCESS_BOUNDARY_POLICY_ID \
            --organization=ORGANIZATION_ID --location=global

POSITIONAL ARGUMENTS
     PrincipalAccessBoundaryPolicy resource - The name of the principal access
     boundary policy to delete.

     Format:
     organizations/{organization_id}/locations/{location}/principalAccessBoundaryPolicies/{principal_access_boundary_policy_id}
     The arguments in this group can be used to specify the attributes of this
     resource.

     This must be specified.

       PRINCIPAL_ACCESS_BOUNDARY_POLICY
          ID of the principalAccessBoundaryPolicy or fully qualified identifier
          for the principalAccessBoundaryPolicy.

          To set the principal_access_boundary_policy attribute:
          + provide the argument principal_access_boundary_policy on the
            command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the principalAccessBoundaryPolicy resource.

          To set the location attribute:
          + provide the argument principal_access_boundary_policy on the
            command line with a fully specified name;
          + provide the argument --location on the command line.

       --organization=ORGANIZATION
          The organization id of the principalAccessBoundaryPolicy resource.

          To set the organization attribute:
          + provide the argument principal_access_boundary_policy on the
            command line with a fully specified name;
          + provide the argument --organization on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --etag=ETAG
        The etag of the principal access boundary policy. If this is provided,
        it must match the server's etag.

     --force
        If set to true, the request will force the deletion of the policy even
        if the policy is referenced in policy bindings.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the iam/v3 API. The full documentation for this API can
    be found at: https://cloud.google.com/iam/

NOTES
    This variant is also available:

        $ gcloud beta iam principal-access-boundary-policies delete
```

### gcloud iam principal-access-boundary-policies describe

Adapted (not in the official docs): in this help text, the `describe` example names the existing resources with placeholders (`ORGANIZATION_ID`, `PRINCIPAL_ACCESS_BOUNDARY_POLICY_ID`), for checking a resource before a change (give it the same location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iam principal-access-boundary-policies describe - get
        PrincipalAccessBoundaryPolicy instance

SYNOPSIS
    gcloud iam principal-access-boundary-policies describe
        (PRINCIPAL_ACCESS_BOUNDARY_POLICY
          : --location=LOCATION --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get PrincipalAccessBoundaryPolicy instance.

EXAMPLES
    To get the details of a single policy PRINCIPAL_ACCESS_BOUNDARY_POLICY_ID in organization ORGANIZATION_ID, run:

        $ gcloud iam principal-access-boundary-policies describe PRINCIPAL_ACCESS_BOUNDARY_POLICY_ID \
            --organization=ORGANIZATION_ID --location=global

POSITIONAL ARGUMENTS
     PrincipalAccessBoundaryPolicy resource - The name of the principal access
     boundary policy to retrieve.

     Format:
     organizations/{organization_id}/locations/{location}/principalAccessBoundaryPolicies/{principal_access_boundary_policy_id}
     The arguments in this group can be used to specify the attributes of this
     resource.

     This must be specified.

       PRINCIPAL_ACCESS_BOUNDARY_POLICY
          ID of the principalAccessBoundaryPolicy or fully qualified identifier
          for the principalAccessBoundaryPolicy.

          To set the principal_access_boundary_policy attribute:
          + provide the argument principal_access_boundary_policy on the
            command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the principalAccessBoundaryPolicy resource.

          To set the location attribute:
          + provide the argument principal_access_boundary_policy on the
            command line with a fully specified name;
          + provide the argument --location on the command line.

       --organization=ORGANIZATION
          The organization id of the principalAccessBoundaryPolicy resource.

          To set the organization attribute:
          + provide the argument principal_access_boundary_policy on the
            command line with a fully specified name;
          + provide the argument --organization on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the iam/v3 API. The full documentation for this API can
    be found at: https://cloud.google.com/iam/

NOTES
    This variant is also available:

        $ gcloud beta iam principal-access-boundary-policies describe
```

### gcloud iam principal-access-boundary-policies list

```text
NAME
    gcloud iam principal-access-boundary-policies list - list
        PrincipalAccessBoundaryPolicy instances

SYNOPSIS
    gcloud iam principal-access-boundary-policies list
        (--location=LOCATION : --organization=ORGANIZATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List PrincipalAccessBoundaryPolicy instances.

EXAMPLES
    To list all policy instances in organization 123, run:

        $ gcloud iam principal-access-boundary-policies list \
            --organization=123 --location=global

REQUIRED FLAGS
     Location resource - The parent resource, which owns the collection of
     principal access boundary policies.

     Format: organizations/{organization_id}/locations/{location} The arguments
     in this group can be used to specify the attributes of this resource.

     This must be specified.

       --location=LOCATION
          ID of the location or fully qualified identifier for the location.

          To set the location attribute:
          + provide the argument --location on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --organization=ORGANIZATION
          The organization id of the location resource.

          To set the organization attribute:
          + provide the argument --location on the command line with a fully
            specified name;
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
    This command uses the iam/v3 API. The full documentation for this API can
    be found at: https://cloud.google.com/iam/

NOTES
    This variant is also available:

        $ gcloud beta iam principal-access-boundary-policies list
```

### gcloud iam principal-access-boundary-policies search-policy-bindings

```text
NAME
    gcloud iam principal-access-boundary-policies search-policy-bindings -
        search Principal Access Boundary Policy Bindings

SYNOPSIS
    gcloud iam principal-access-boundary-policies search-policy-bindings
        (PRINCIPAL_ACCESS_BOUNDARY_POLICY
          : --location=LOCATION --organization=ORGANIZATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Search all policy bindings that bind a specific policy if a user has
    searchPolicyBindings permission on that policy.

EXAMPLES
    To search policy bindings associated with Principal Access Boundary Policy,
    run:

    $ gcloud iam principal-access-boundary-policies \        search-policy-bindings my-policy --organization=123 \
        --location=global

POSITIONAL ARGUMENTS
     PrincipalAccessBoundaryPolicy resource - The name of the principal access
     boundary policy. Format:
     organizations/{organization_id}/locations/{location}/principalAccessBoundaryPolicies/{principal_access_boundary_policy_id}
     The arguments in this group can be used to specify the attributes of this
     resource.

     This must be specified.

       PRINCIPAL_ACCESS_BOUNDARY_POLICY
          ID of the principalAccessBoundaryPolicy or fully qualified identifier
          for the principalAccessBoundaryPolicy.

          To set the principal_access_boundary_policy attribute:
          + provide the argument principal_access_boundary_policy on the
            command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the principalAccessBoundaryPolicy resource.

          To set the location attribute:
          + provide the argument principal_access_boundary_policy on the
            command line with a fully specified name;
          + provide the argument --location on the command line.

       --organization=ORGANIZATION
          The organization id of the principalAccessBoundaryPolicy resource.

          To set the organization attribute:
          + provide the argument principal_access_boundary_policy on the
            command line with a fully specified name;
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
    This command uses the iam/v3 API. The full documentation for this API can
    be found at: https://cloud.google.com/iam/

NOTES
    This variant is also available:

        $ gcloud beta iam principal-access-boundary-policies \
            search-policy-bindings
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined.

```bash
gcloud iam principal-access-boundary-policies search-policy-bindings my-policy \
    --organization=123 \
    --location=global
```

### gcloud iam principal-access-boundary-policies update

Adapted (not in the official docs): in this help text, the `update` example names the existing resources with placeholders (`ORGANIZATION_ID`, `PRINCIPAL_ACCESS_BOUNDARY_POLICY_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iam principal-access-boundary-policies update - update
        PrincipalAccessBoundaryPolicy instance

SYNOPSIS
    gcloud iam principal-access-boundary-policies update
        (PRINCIPAL_ACCESS_BOUNDARY_POLICY
          : --location=LOCATION --organization=ORGANIZATION) [--async]
        [--display-name=DISPLAY_NAME] [--etag=ETAG]
        [--annotations=[ANNOTATIONS,...]
          | --update-annotations=[UPDATE_ANNOTATIONS,...] --clear-annotations
          | --remove-annotations=REMOVE_ANNOTATIONS]
        [--clear-details
          --details-enforcement-version=DETAILS_ENFORCEMENT_VERSION
          --details-rules=[description=DESCRIPTION],
          [effect=EFFECT],[resources=RESOURCES]
          | --add-details-rules=[description=DESCRIPTION],
          [effect=EFFECT],[resources=RESOURCES] --clear-details-rules
          | --remove-details-rules=[description=DESCRIPTION],
          [effect=EFFECT],[resources=RESOURCES]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update PrincipalAccessBoundaryPolicy instance.

EXAMPLES
    To update display name of PRINCIPAL_ACCESS_BOUNDARY_POLICY_ID in organization ORGANIZATION_ID, run:

        $ gcloud iam principal-access-boundary-policies update PRINCIPAL_ACCESS_BOUNDARY_POLICY_ID \
            --organization=ORGANIZATION_ID --location=global \
            --display-name=new-display-name

POSITIONAL ARGUMENTS
     PrincipalAccessBoundaryPolicy resource - Identifier. The resource name of
     the principal access boundary policy.

     The following format is supported:
     organizations/{organization_id}/locations/{location}/principalAccessBoundaryPolicies/{policy_id}
     The arguments in this group can be used to specify the attributes of this
     resource.

     This must be specified.

       PRINCIPAL_ACCESS_BOUNDARY_POLICY
          ID of the principalAccessBoundaryPolicy or fully qualified identifier
          for the principalAccessBoundaryPolicy.

          To set the principal_access_boundary_policy attribute:
          + provide the argument principal_access_boundary_policy on the
            command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the principalAccessBoundaryPolicy resource.

          To set the location attribute:
          + provide the argument principal_access_boundary_policy on the
            command line with a fully specified name;
          + provide the argument --location on the command line.

       --organization=ORGANIZATION
          The organization id of the principalAccessBoundaryPolicy resource.

          To set the organization attribute:
          + provide the argument principal_access_boundary_policy on the
            command line with a fully specified name;
          + provide the argument --organization on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --display-name=DISPLAY_NAME
        The description of the principal access boundary policy. Must be less
        than or equal to 63 characters.

     --etag=ETAG
        The etag for the principal access boundary. If this is provided on
        update, it must match the server's etag.

     Update annotations.

     At most one of these can be specified:

       --annotations=[ANNOTATIONS,...]
          Set annotations to new value. User defined annotations. See
          https://google.aip.dev/148#annotations for more details such as
          format and size limitations.

           KEY
              Sets KEY value.

           VALUE
              Sets VALUE value.

          Shorthand Example:

              --annotations=string=string

          JSON Example:

              --annotations='{"string": "string"}'

          File Example:

              --annotations=path_to_file.(yaml|json)

       Or at least one of these can be specified:

         --update-annotations=[UPDATE_ANNOTATIONS,...]
            Update annotations value or add key value pair. User defined
            annotations. See https://google.aip.dev/148#annotations for more
            details such as format and size limitations.

             KEY
                Sets KEY value.

             VALUE
                Sets VALUE value.

            Shorthand Example:

                --update-annotations=string=string

            JSON Example:

                --update-annotations='{"string": "string"}'

            File Example:

                --update-annotations=path_to_file.(yaml|json)

         At most one of these can be specified:

           --clear-annotations
              Clear annotations value and set to empty map.

           --remove-annotations=REMOVE_ANNOTATIONS
              Remove existing value from map annotations. Sets
              remove_annotations value.

              Shorthand Example:

                  --remove-annotations=string,string

              JSON Example:

                  --remove-annotations=["string"]

              File Example:

                  --remove-annotations=path_to_file.(yaml|json)

     Principal access boundary policy details

     --clear-details
        Set googleIamV3PrincipalAccessBoundaryPolicy.details back to default
        value.

     --details-enforcement-version=DETAILS_ENFORCEMENT_VERSION
        The version number (for example, 1 or latest) that indicates which
        permissions are able to be blocked by the policy. If empty, the PAB
        policy version will be set to the most recent version number at the
        time of the policy's creation.

     Update details_rules.

     At most one of these can be specified:

       --details-rules=[description=DESCRIPTION],[effect=EFFECT],[resources=RESOURCES]
          Set details_rules to new value. A list of principal access boundary
          policy rules. The number of rules in a policy is limited to 500.

           description
              The description of the principal access boundary policy rule.
              Must be less than or equal to 256 characters.

           effect
              The access relationship of principals to the resources in this
              rule.

           resources
              A list of Resource Manager resources. If a resource is listed in
              the rule, then the rule applies for that resource and its
              descendants. The number of resources in a policy is limited to
              500 across all rules in the policy.

              The following resource types are supported:

              - Organizations, such as
                //cloudresourcemanager.googleapis.com/organizations/123.
              - Folders, such as
                //cloudresourcemanager.googleapis.com/folders/123.
              - Projects, such as
                //cloudresourcemanager.googleapis.com/projects/123 or
                //cloudresourcemanager.googleapis.com/projects/my-project-id.

          Shorthand Example:

              --details-rules=description=string,effect=string,resources=[string] --details-rules=description=string,effect=string,resources=[string]

          JSON Example:

              --details-rules='[{"description": "string", "effect": "string", "resources": ["string"]}]'

          File Example:

              --details-rules=path_to_file.(yaml|json)

       Or at least one of these can be specified:

         --add-details-rules=[description=DESCRIPTION],[effect=EFFECT],[resources=RESOURCES]
            Add new value to details_rules list. A list of principal access
            boundary policy rules. The number of rules in a policy is limited
            to 500.

             description
                The description of the principal access boundary policy rule.
                Must be less than or equal to 256 characters.

             effect
                The access relationship of principals to the resources in this
                rule.

             resources
                A list of Resource Manager resources. If a resource is listed
                in the rule, then the rule applies for that resource and its
                descendants. The number of resources in a policy is limited to
                500 across all rules in the policy.

                The following resource types are supported:

                o Organizations, such as
                  //cloudresourcemanager.googleapis.com/organizations/123.
                o Folders, such as
                  //cloudresourcemanager.googleapis.com/folders/123.
                o Projects, such as
                  //cloudresourcemanager.googleapis.com/projects/123 or
                  //cloudresourcemanager.googleapis.com/projects/my-project-id.

            Shorthand Example:

                --add-details-rules=description=string,effect=string,resources=[string] --add-details-rules=description=string,effect=string,resources=[string]

            JSON Example:

                --add-details-rules='[{"description": "string", "effect": "string", "resources": ["string"]}]'

            File Example:

                --add-details-rules=path_to_file.(yaml|json)

         At most one of these can be specified:

           --clear-details-rules
              Clear details_rules value and set to empty list.

           --remove-details-rules=[description=DESCRIPTION],[effect=EFFECT],[resources=RESOURCES]
              Remove existing value from details_rules list. A list of
              principal access boundary policy rules. The number of rules in a
              policy is limited to 500.

               description
                  The description of the principal access boundary policy rule.
                  Must be less than or equal to 256 characters.

               effect
                  The access relationship of principals to the resources in
                  this rule.

               resources
                  A list of Resource Manager resources. If a resource is listed
                  in the rule, then the rule applies for that resource and its
                  descendants. The number of resources in a policy is limited
                  to 500 across all rules in the policy.

                  The following resource types are supported:

                  * Organizations, such as
                    //cloudresourcemanager.googleapis.com/organizations/123.
                  * Folders, such as
                    //cloudresourcemanager.googleapis.com/folders/123.
                  * Projects, such as
                    //cloudresourcemanager.googleapis.com/projects/123 or
                    //cloudresourcemanager.googleapis.com/projects/my-project-id.

              Shorthand Example:

                  --remove-details-rules=description=string,effect=string,resources=[string] --remove-details-rules=description=string,effect=string,resources=[string]

              JSON Example:

                  --remove-details-rules='[{"description": "string", "effect": "string", "resources": ["string"]}]'

              File Example:

                  --remove-details-rules=path_to_file.(yaml|json)

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the iam/v3 API. The full documentation for this API can
    be found at: https://cloud.google.com/iam/

NOTES
    This variant is also available:

        $ gcloud beta iam principal-access-boundary-policies update
```

### gcloud beta iam principal-access-boundary-policies create

```text
NAME
    gcloud beta iam principal-access-boundary-policies create - create
        PrincipalAccessBoundaryPolicy instance

SYNOPSIS
    gcloud beta iam principal-access-boundary-policies create
        (PRINCIPAL_ACCESS_BOUNDARY_POLICY
          : --location=LOCATION --organization=ORGANIZATION)
        [--annotations=[ANNOTATIONS,...]] [--async]
        [--display-name=DISPLAY_NAME] [--etag=ETAG]
        [[--details-rules=[description=DESCRIPTION],
          [effect=EFFECT],[resources=RESOURCES]
          : --details-enforcement-version=DETAILS_ENFORCEMENT_VERSION]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta iam principal-access-boundary-policies delete

```text
NAME
    gcloud beta iam principal-access-boundary-policies delete - delete
        PrincipalAccessBoundaryPolicy instance

SYNOPSIS
    gcloud beta iam principal-access-boundary-policies delete
        (PRINCIPAL_ACCESS_BOUNDARY_POLICY
          : --location=LOCATION --organization=ORGANIZATION) [--async]
        [--etag=ETAG] [--force] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta iam principal-access-boundary-policies describe

```text
NAME
    gcloud beta iam principal-access-boundary-policies describe - get
        PrincipalAccessBoundaryPolicy instance

SYNOPSIS
    gcloud beta iam principal-access-boundary-policies describe
        (PRINCIPAL_ACCESS_BOUNDARY_POLICY
          : --location=LOCATION --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta iam principal-access-boundary-policies list

```text
NAME
    gcloud beta iam principal-access-boundary-policies list - list
        PrincipalAccessBoundaryPolicy instances

SYNOPSIS
    gcloud beta iam principal-access-boundary-policies list
        (--location=LOCATION : --organization=ORGANIZATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta iam principal-access-boundary-policies search-policy-bindings

```text
NAME
    gcloud beta iam principal-access-boundary-policies search-policy-bindings -
        search Principal Access Boundary Policy Bindings

SYNOPSIS
    gcloud beta iam principal-access-boundary-policies search-policy-bindings
        (PRINCIPAL_ACCESS_BOUNDARY_POLICY
          : --location=LOCATION --organization=ORGANIZATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta iam principal-access-boundary-policies update

```text
NAME
    gcloud beta iam principal-access-boundary-policies update - update
        PrincipalAccessBoundaryPolicy instance

SYNOPSIS
    gcloud beta iam principal-access-boundary-policies update
        (PRINCIPAL_ACCESS_BOUNDARY_POLICY
          : --location=LOCATION --organization=ORGANIZATION) [--async]
        [--display-name=DISPLAY_NAME] [--etag=ETAG]
        [--annotations=[ANNOTATIONS,...]
          | --update-annotations=[UPDATE_ANNOTATIONS,...] --clear-annotations
          | --remove-annotations=REMOVE_ANNOTATIONS]
        [--clear-details
          --details-enforcement-version=DETAILS_ENFORCEMENT_VERSION
          --details-rules=[description=DESCRIPTION],
          [effect=EFFECT],[resources=RESOURCES]
          | --add-details-rules=[description=DESCRIPTION],
          [effect=EFFECT],[resources=RESOURCES] --clear-details-rules
          | --remove-details-rules=[description=DESCRIPTION],
          [effect=EFFECT],[resources=RESOURCES]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud iam principal-access-boundary-policies create` | `PRINCIPAL_ACCESS_BOUNDARY_POLICY` | POSITIONAL ARGUMENTS | ID of the principalAccessBoundaryPolicy or fully qualified identifier for the principalAccessBoundaryPolicy. |
| `gcloud iam principal-access-boundary-policies create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the principalAccessBoundaryPolicy resource. |
| `gcloud iam principal-access-boundary-policies create` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The organization id of the principalAccessBoundaryPolicy resource. |
| `gcloud iam principal-access-boundary-policies create` | `--annotations=[ANNOTATIONS,...]` | FLAGS | User defined annotations. |
| `gcloud iam principal-access-boundary-policies create` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud iam principal-access-boundary-policies create` | `--display-name=DISPLAY_NAME` | FLAGS | The description of the principal access boundary policy. |
| `gcloud iam principal-access-boundary-policies create` | `--etag=ETAG` | FLAGS | The etag for the principal access boundary. |
| `gcloud iam principal-access-boundary-policies create` | `--details-rules=[description=DESCRIPTION],[effect=EFFECT],[resources=RESOURCES]` | FLAGS | Required, A list of principal access boundary policy rules. |
| `gcloud iam principal-access-boundary-policies create` | `--details-enforcement-version=DETAILS_ENFORCEMENT_VERSION` | FLAGS | The version number (for example, 1 or latest) that indicates which permissions are able to be blocked by the policy. |
| `gcloud iam principal-access-boundary-policies delete` | `PRINCIPAL_ACCESS_BOUNDARY_POLICY` | POSITIONAL ARGUMENTS | ID of the principalAccessBoundaryPolicy or fully qualified identifier for the principalAccessBoundaryPolicy. |
| `gcloud iam principal-access-boundary-policies delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the principalAccessBoundaryPolicy resource. |
| `gcloud iam principal-access-boundary-policies delete` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The organization id of the principalAccessBoundaryPolicy resource. |
| `gcloud iam principal-access-boundary-policies delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud iam principal-access-boundary-policies delete` | `--etag=ETAG` | FLAGS | The etag of the principal access boundary policy. |
| `gcloud iam principal-access-boundary-policies delete` | `--force` | FLAGS | If set to true, the request will force the deletion of the policy even if the policy is referenced in policy bindings. |
| `gcloud iam principal-access-boundary-policies describe` | `PRINCIPAL_ACCESS_BOUNDARY_POLICY` | POSITIONAL ARGUMENTS | ID of the principalAccessBoundaryPolicy or fully qualified identifier for the principalAccessBoundaryPolicy. |
| `gcloud iam principal-access-boundary-policies describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the principalAccessBoundaryPolicy resource. |
| `gcloud iam principal-access-boundary-policies describe` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The organization id of the principalAccessBoundaryPolicy resource. |
| `gcloud iam principal-access-boundary-policies list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud iam principal-access-boundary-policies list` | `--organization=ORGANIZATION` | REQUIRED FLAGS | The organization id of the location resource. |
| `gcloud iam principal-access-boundary-policies list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud iam principal-access-boundary-policies list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud iam principal-access-boundary-policies list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud iam principal-access-boundary-policies list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud iam principal-access-boundary-policies list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud iam principal-access-boundary-policies search-policy-bindings` | `PRINCIPAL_ACCESS_BOUNDARY_POLICY` | POSITIONAL ARGUMENTS | ID of the principalAccessBoundaryPolicy or fully qualified identifier for the principalAccessBoundaryPolicy. |
| `gcloud iam principal-access-boundary-policies search-policy-bindings` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the principalAccessBoundaryPolicy resource. |
| `gcloud iam principal-access-boundary-policies search-policy-bindings` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The organization id of the principalAccessBoundaryPolicy resource. |
| `gcloud iam principal-access-boundary-policies search-policy-bindings` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud iam principal-access-boundary-policies search-policy-bindings` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud iam principal-access-boundary-policies search-policy-bindings` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud iam principal-access-boundary-policies search-policy-bindings` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud iam principal-access-boundary-policies update` | `PRINCIPAL_ACCESS_BOUNDARY_POLICY` | POSITIONAL ARGUMENTS | ID of the principalAccessBoundaryPolicy or fully qualified identifier for the principalAccessBoundaryPolicy. |
| `gcloud iam principal-access-boundary-policies update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the principalAccessBoundaryPolicy resource. |
| `gcloud iam principal-access-boundary-policies update` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The organization id of the principalAccessBoundaryPolicy resource. |
| `gcloud iam principal-access-boundary-policies update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud iam principal-access-boundary-policies update` | `--display-name=DISPLAY_NAME` | FLAGS | The description of the principal access boundary policy. |
| `gcloud iam principal-access-boundary-policies update` | `--etag=ETAG` | FLAGS | The etag for the principal access boundary. |
| `gcloud iam principal-access-boundary-policies update` | `--annotations=[ANNOTATIONS,...]` | FLAGS | Set annotations to new value. |
| `gcloud iam principal-access-boundary-policies update` | `--update-annotations=[UPDATE_ANNOTATIONS,...]` | FLAGS | Update annotations value or add key value pair. |
| `gcloud iam principal-access-boundary-policies update` | `--clear-annotations` | FLAGS | Clear annotations value and set to empty map. |
| `gcloud iam principal-access-boundary-policies update` | `--remove-annotations=REMOVE_ANNOTATIONS` | FLAGS | Remove existing value from map annotations. |
| `gcloud iam principal-access-boundary-policies update` | `--clear-details` | FLAGS | Set googleIamV3PrincipalAccessBoundaryPolicy.details back to default value. |
| `gcloud iam principal-access-boundary-policies update` | `--details-enforcement-version=DETAILS_ENFORCEMENT_VERSION` | FLAGS | The version number (for example, 1 or latest) that indicates which permissions are able to be blocked by the policy. |
| `gcloud iam principal-access-boundary-policies update` | `--details-rules=[description=DESCRIPTION],[effect=EFFECT],[resources=RESOURCES]` | FLAGS | Set details\_rules to new value. |
| `gcloud iam principal-access-boundary-policies update` | `--add-details-rules=[description=DESCRIPTION],[effect=EFFECT],[resources=RESOURCES]` | FLAGS | Add new value to details\_rules list. |
| `gcloud iam principal-access-boundary-policies update` | `--clear-details-rules` | FLAGS | Clear details\_rules value and set to empty list. |
| `gcloud iam principal-access-boundary-policies update` | `--remove-details-rules=[description=DESCRIPTION],[effect=EFFECT],[resources=RESOURCES]` | FLAGS | Remove existing value from details\_rules list. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use placeholders for resource IDs, for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name the existing resources with fixed IDs (such as the organization `123` and `my-policy`); the examples here write them as placeholders (`ORGANIZATION_ID`, `PRINCIPAL_ACCESS_BOUNDARY_POLICY_ID`), also in their descriptions. Replace the placeholders with your values, and check the target first with `describe` using the same organization, location and ID as the change.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/principal-access-boundary-policies (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
