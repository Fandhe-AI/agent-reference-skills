---
source: https://docs.cloud.google.com/sdk/gcloud/reference/deploy/custom-target-types
---

# gcloud deploy custom-target-types

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud deploy custom-target-types add-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains and name the existing resources with placeholders (`CUSTOM_TARGET_TYPE_ID`), also in their descriptions; the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud deploy custom-target-types add-iam-policy-binding - add IAM policy
        binding for a Cloud Deploy Custom Target Type

SYNOPSIS
    gcloud deploy custom-target-types add-iam-policy-binding
        (CUSTOM_TARGET_TYPE : --region=REGION) --member=PRINCIPAL --role=ROLE
        [--condition=[KEY=VALUE,...] | --condition-from-file=PATH_TO_FILE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Adds a policy binding to the IAM policy of a Cloud Deploy Custom Target
    Type. One binding consists of a member and a role.

    See https://cloud.google.com/iam/docs/managing-policies for details of the
    policy file format and contents.

EXAMPLES
    To add an IAM policy binding for the role of
    roles/clouddeploy.customTargetTypeAdmin for the user PRINCIPAL_EMAIL on
    CUSTOM_TARGET_TYPE_ID with the region us-central1, run:

        $ gcloud deploy custom-target-types add-iam-policy-binding \
            CUSTOM_TARGET_TYPE_ID --region='us-central1' \
            --member='user:PRINCIPAL_EMAIL' \
            --role='roles/clouddeploy.customTargetTypeAdmin' \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Custom target type resource - The custom target type for which to add the
     IAM policy binding. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument custom_target_type on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CUSTOM_TARGET_TYPE
          ID of the custom target type or fully qualified identifier for the
          custom target type.

          To set the custom_target_type attribute:
          + provide the argument custom_target_type on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Location of the custom target type.

          To set the region attribute:
          + provide the argument custom_target_type on the command line with
            a fully specified name;
          + provide the argument --region on the command line;
          + set the property deploy/region.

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
    This command uses the clouddeploy/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/deploy/

NOTES
    These variants are also available:

        $ gcloud alpha deploy custom-target-types add-iam-policy-binding

        $ gcloud beta deploy custom-target-types add-iam-policy-binding
```

### gcloud deploy custom-target-types delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud deploy custom-target-types delete - delete a custom target type

SYNOPSIS
    gcloud deploy custom-target-types delete
        (CUSTOM_TARGET_TYPE : --region=REGION) [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a custom target type for a specified region.

EXAMPLES
    The following command will delete custom target type
    test-custom-target-type, in region us-central1:

        $ gcloud deploy custom-target-types delete test-custom-target-type \
            --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Custom target type resource - The name of the custom target type to
     delete. The arguments in this group can be used to specify the attributes
     of this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument custom_target_type on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CUSTOM_TARGET_TYPE
          ID of the custom target type or fully qualified identifier for the
          custom target type.

          To set the custom_target_type attribute:
          + provide the argument custom_target_type on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Location of the custom target type.

          To set the region attribute:
          + provide the argument custom_target_type on the command line with
            a fully specified name;
          + provide the argument --region on the command line;
          + set the property deploy/region.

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
    This command uses the clouddeploy/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/deploy/

NOTES
    These variants are also available:

        $ gcloud alpha deploy custom-target-types delete

        $ gcloud beta deploy custom-target-types delete
```

### gcloud deploy custom-target-types describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud deploy custom-target-types describe - show details for a custom
        target type

SYNOPSIS
    gcloud deploy custom-target-types describe
        (CUSTOM_TARGET_TYPE : --region=REGION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Show details for a specified custom target type.

EXAMPLES
    To show details about a custom target type test-custom-target-type in
    region us-central, run:

        $ gcloud deploy custom-target-types describe \
            test-custom-target-type --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Custom target type resource - The name of the custom target type you want
     to describe. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument custom_target_type on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CUSTOM_TARGET_TYPE
          ID of the custom target type or fully qualified identifier for the
          custom target type.

          To set the custom_target_type attribute:
          + provide the argument custom_target_type on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Location of the custom target type.

          To set the region attribute:
          + provide the argument custom_target_type on the command line with
            a fully specified name;
          + provide the argument --region on the command line;
          + set the property deploy/region.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the clouddeploy/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/deploy/

NOTES
    These variants are also available:

        $ gcloud alpha deploy custom-target-types describe

        $ gcloud beta deploy custom-target-types describe
```

### gcloud deploy custom-target-types export

Adapted (not in the official docs): in this help text, the `export` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud deploy custom-target-types export - returns the .yaml definition of
        the specified custom target type

SYNOPSIS
    gcloud deploy custom-target-types export
        (CUSTOM_TARGET_TYPE : --region=REGION) [--destination=DESTINATION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    The exported yaml definition can be applied by deploy apply command.

EXAMPLES
    To return the .yaml definition of the custom target type
    test-custom-target-type, in region us-central1, run:

        $ gcloud deploy custom-target-types export test-custom-target-type \
            --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Custom target type resource - The name of the Custom Target Type. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument custom_target_type on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CUSTOM_TARGET_TYPE
          ID of the custom_target_type or fully qualified identifier for the
          custom_target_type.

          To set the custom_target_type attribute:
          + provide the argument custom_target_type on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          The Cloud region for the custom_target_type. Alternatively, set the
          property [deploy/region].

          To set the region attribute:
          + provide the argument custom_target_type on the command line with
            a fully specified name;
          + provide the argument --region on the command line;
          + set the property deploy/region.

FLAGS
     --destination=DESTINATION
        Path to a YAML file where the configuration will be exported.
        Alternatively, you may omit this flag to write to standard output.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha deploy custom-target-types export

        $ gcloud beta deploy custom-target-types export
```

### gcloud deploy custom-target-types get-iam-policy

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the `get-iam-policy` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CUSTOM_TARGET_TYPE_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud deploy custom-target-types get-iam-policy - get the IAM policy for a
        Cloud Deploy Custom Target Type

SYNOPSIS
    gcloud deploy custom-target-types get-iam-policy
        (CUSTOM_TARGET_TYPE : --region=REGION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud deploy custom-target-types get-iam-policy displays the IAM policy
    associated with a Cloud Deploy Custom Target Type. If formatted as JSON,
    the output can be edited and used as a policy file for set-iam-policy. The
    output includes an "etag" field identifying the version emitted and
    allowing detection of concurrent policy updates; see $ gcloud deploy
    custom-target-types set-iam-policy for additional details.

EXAMPLES
    To print the IAM policy for a custom target type CUSTOM_TARGET_TYPE_ID in
    region us-central1, run:

        $ gcloud deploy custom-target-types get-iam-policy \
            CUSTOM_TARGET_TYPE_ID --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Custom target type resource - The custom target type for which to display
     the IAM policy. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument custom_target_type on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CUSTOM_TARGET_TYPE
          ID of the custom target type or fully qualified identifier for the
          custom target type.

          To set the custom_target_type attribute:
          + provide the argument custom_target_type on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Location of the custom target type.

          To set the region attribute:
          + provide the argument custom_target_type on the command line with
            a fully specified name;
          + provide the argument --region on the command line;
          + set the property deploy/region.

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
    This command uses the clouddeploy/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/deploy/

NOTES
    These variants are also available:

        $ gcloud alpha deploy custom-target-types get-iam-policy

        $ gcloud beta deploy custom-target-types get-iam-policy
```

### gcloud deploy custom-target-types list

```text
NAME
    gcloud deploy custom-target-types list - list the custom target types

SYNOPSIS
    gcloud deploy custom-target-types list [--region=REGION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List the custom target types for a specified region.

EXAMPLES
    To list the custom target types in region us-central1, run:

        $ gcloud deploy custom-target-types list --region=us-central1

FLAGS
     Location resource - The region for which you want to list the custom
     target types. This represents a Cloud resource. (NOTE) Some attributes are
     not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --region on the command line with a fully
        specified name;
      * set the property deploy/region with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --region=REGION
        ID of the location or fully qualified identifier for the location.

        To set the region attribute:
        * provide the argument --region on the command line;
        * set the property deploy/region.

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
    This command uses the clouddeploy/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/deploy/

NOTES
    These variants are also available:

        $ gcloud alpha deploy custom-target-types list

        $ gcloud beta deploy custom-target-types list
```

### gcloud deploy custom-target-types remove-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains and name the existing resources with placeholders (`CUSTOM_TARGET_TYPE_ID`), also in their descriptions; the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud deploy custom-target-types remove-iam-policy-binding - remove an IAM
        policy binding for a Cloud Deploy Custom Target Type

SYNOPSIS
    gcloud deploy custom-target-types remove-iam-policy-binding
        (CUSTOM_TARGET_TYPE : --region=REGION) --member=PRINCIPAL --role=ROLE
        [--all | --condition=[KEY=VALUE,...]
          | --condition-from-file=PATH_TO_FILE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Removes a policy binding to the IAM policy of a Cloud Deploy Custom Target
    Type. One binding consists of a member and a role.

    See https://cloud.google.com/iam/docs/managing-policies for details of the
    policy file format and contents.

EXAMPLES
    To remove an IAM policy binding for the role of
    roles/clouddeploy.customTargetTypeAdmin for the user PRINCIPAL_EMAIL on
    CUSTOM_TARGET_TYPE_ID with the region us-central1, run:

        $ gcloud deploy custom-target-types remove-iam-policy-binding \
            CUSTOM_TARGET_TYPE_ID --region='us-central1' \
            --member='user:PRINCIPAL_EMAIL' \
            --role='roles/clouddeploy.customTargetTypeAdmin' \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Custom target type resource - The custom target type for which to remove
     the IAM policy binding. The arguments in this group can be used to specify
     the attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument custom_target_type on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CUSTOM_TARGET_TYPE
          ID of the custom target type or fully qualified identifier for the
          custom target type.

          To set the custom_target_type attribute:
          + provide the argument custom_target_type on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Location of the custom target type.

          To set the region attribute:
          + provide the argument custom_target_type on the command line with
            a fully specified name;
          + provide the argument --region on the command line;
          + set the property deploy/region.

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
    This command uses the clouddeploy/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/deploy/

NOTES
    These variants are also available:

        $ gcloud alpha deploy custom-target-types remove-iam-policy-binding

        $ gcloud beta deploy custom-target-types remove-iam-policy-binding
```

### gcloud deploy custom-target-types set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud deploy custom-target-types set-iam-policy - set the IAM policy for a
        Cloud Deploy Custom Target Type

SYNOPSIS
    gcloud deploy custom-target-types set-iam-policy
        (CUSTOM_TARGET_TYPE : --region=REGION) POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Set the IAM policy associated with a Cloud Deploy Custom Target Type.

    See https://cloud.google.com/iam/docs/managing-policies for details of the
    policy file format and contents.

EXAMPLES
    See https://cloud.google.com/iam/docs/managing-policies for details of the
    policy file format and contents.

POSITIONAL ARGUMENTS
     Custom target type resource - The custom target type for which to set the
     IAM policy. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument custom_target_type on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CUSTOM_TARGET_TYPE
          ID of the custom target type or fully qualified identifier for the
          custom target type.

          To set the custom_target_type attribute:
          + provide the argument custom_target_type on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Location of the custom target type.

          To set the region attribute:
          + provide the argument custom_target_type on the command line with
            a fully specified name;
          + provide the argument --region on the command line;
          + set the property deploy/region.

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
    This command uses the clouddeploy/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/deploy/

NOTES
    These variants are also available:

        $ gcloud alpha deploy custom-target-types set-iam-policy

        $ gcloud beta deploy custom-target-types set-iam-policy
```

Adapted (not in the official docs): read-only example in place of the removed `set-iam-policy` example; it shows the current IAM policy of the same resource and changes nothing (see Notes).

```bash
gcloud deploy custom-target-types get-iam-policy CUSTOM_TARGET_TYPE_ID \
    --region=us-central1 \
    --project=PROJECT_ID
```

### gcloud beta deploy custom-target-types add-iam-policy-binding

```text
NAME
    gcloud beta deploy custom-target-types add-iam-policy-binding - add IAM
        policy binding for a Cloud Deploy Custom Target Type

SYNOPSIS
    gcloud beta deploy custom-target-types add-iam-policy-binding
        (CUSTOM_TARGET_TYPE : --region=REGION) --member=PRINCIPAL --role=ROLE
        [--condition=[KEY=VALUE,...] | --condition-from-file=PATH_TO_FILE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta deploy custom-target-types delete

```text
NAME
    gcloud beta deploy custom-target-types delete - delete a custom target type

SYNOPSIS
    gcloud beta deploy custom-target-types delete
        (CUSTOM_TARGET_TYPE : --region=REGION) [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta deploy custom-target-types describe

```text
NAME
    gcloud beta deploy custom-target-types describe - show details for a custom
        target type

SYNOPSIS
    gcloud beta deploy custom-target-types describe
        (CUSTOM_TARGET_TYPE : --region=REGION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta deploy custom-target-types export

```text
NAME
    gcloud beta deploy custom-target-types export - returns the .yaml
        definition of the specified custom target type

SYNOPSIS
    gcloud beta deploy custom-target-types export
        (CUSTOM_TARGET_TYPE : --region=REGION) [--destination=DESTINATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta deploy custom-target-types get-iam-policy

```text
NAME
    gcloud beta deploy custom-target-types get-iam-policy - get the IAM policy
        for a Cloud Deploy Custom Target Type

SYNOPSIS
    gcloud beta deploy custom-target-types get-iam-policy
        (CUSTOM_TARGET_TYPE : --region=REGION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta deploy custom-target-types list

```text
NAME
    gcloud beta deploy custom-target-types list - list the custom target types

SYNOPSIS
    gcloud beta deploy custom-target-types list [--region=REGION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta deploy custom-target-types remove-iam-policy-binding

```text
NAME
    gcloud beta deploy custom-target-types remove-iam-policy-binding - remove
        an IAM policy binding for a Cloud Deploy Custom Target Type

SYNOPSIS
    gcloud beta deploy custom-target-types remove-iam-policy-binding
        (CUSTOM_TARGET_TYPE : --region=REGION) --member=PRINCIPAL --role=ROLE
        [--all | --condition=[KEY=VALUE,...]
          | --condition-from-file=PATH_TO_FILE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta deploy custom-target-types set-iam-policy

```text
NAME
    gcloud beta deploy custom-target-types set-iam-policy - set the IAM policy
        for a Cloud Deploy Custom Target Type

SYNOPSIS
    gcloud beta deploy custom-target-types set-iam-policy
        (CUSTOM_TARGET_TYPE : --region=REGION) POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha deploy custom-target-types add-iam-policy-binding

```text
NAME
    gcloud alpha deploy custom-target-types add-iam-policy-binding - add IAM
        policy binding for a Cloud Deploy Custom Target Type

SYNOPSIS
    gcloud alpha deploy custom-target-types add-iam-policy-binding
        (CUSTOM_TARGET_TYPE : --region=REGION) --member=PRINCIPAL --role=ROLE
        [--condition=[KEY=VALUE,...] | --condition-from-file=PATH_TO_FILE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha deploy custom-target-types delete

```text
NAME
    gcloud alpha deploy custom-target-types delete - delete a custom target
        type

SYNOPSIS
    gcloud alpha deploy custom-target-types delete
        (CUSTOM_TARGET_TYPE : --region=REGION) [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha deploy custom-target-types describe

```text
NAME
    gcloud alpha deploy custom-target-types describe - show details for a
        custom target type

SYNOPSIS
    gcloud alpha deploy custom-target-types describe
        (CUSTOM_TARGET_TYPE : --region=REGION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha deploy custom-target-types export

```text
NAME
    gcloud alpha deploy custom-target-types export - returns the .yaml
        definition of the specified custom target type

SYNOPSIS
    gcloud alpha deploy custom-target-types export
        (CUSTOM_TARGET_TYPE : --region=REGION) [--destination=DESTINATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha deploy custom-target-types get-iam-policy

```text
NAME
    gcloud alpha deploy custom-target-types get-iam-policy - get the IAM policy
        for a Cloud Deploy Custom Target Type

SYNOPSIS
    gcloud alpha deploy custom-target-types get-iam-policy
        (CUSTOM_TARGET_TYPE : --region=REGION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha deploy custom-target-types list

```text
NAME
    gcloud alpha deploy custom-target-types list - list the custom target types

SYNOPSIS
    gcloud alpha deploy custom-target-types list [--region=REGION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha deploy custom-target-types remove-iam-policy-binding

```text
NAME
    gcloud alpha deploy custom-target-types remove-iam-policy-binding - remove
        an IAM policy binding for a Cloud Deploy Custom Target Type

SYNOPSIS
    gcloud alpha deploy custom-target-types remove-iam-policy-binding
        (CUSTOM_TARGET_TYPE : --region=REGION) --member=PRINCIPAL --role=ROLE
        [--all | --condition=[KEY=VALUE,...]
          | --condition-from-file=PATH_TO_FILE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha deploy custom-target-types set-iam-policy

```text
NAME
    gcloud alpha deploy custom-target-types set-iam-policy - set the IAM policy
        for a Cloud Deploy Custom Target Type

SYNOPSIS
    gcloud alpha deploy custom-target-types set-iam-policy
        (CUSTOM_TARGET_TYPE : --region=REGION) POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud deploy custom-target-types add-iam-policy-binding` | `CUSTOM_TARGET_TYPE` | POSITIONAL ARGUMENTS | ID of the custom target type or fully qualified identifier for the custom target type. |
| `gcloud deploy custom-target-types add-iam-policy-binding` | `--region=REGION` | POSITIONAL ARGUMENTS | Location of the custom target type. |
| `gcloud deploy custom-target-types add-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to add the binding for. |
| `gcloud deploy custom-target-types add-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | Role name to assign to the principal. |
| `gcloud deploy custom-target-types add-iam-policy-binding` | `--condition=[KEY=VALUE,...]` | OPTIONAL FLAGS | A condition to include in the binding. |
| `gcloud deploy custom-target-types add-iam-policy-binding` | `--condition-from-file=PATH_TO_FILE` | OPTIONAL FLAGS | Path to a local JSON or YAML file that defines the condition. |
| `gcloud deploy custom-target-types delete` | `CUSTOM_TARGET_TYPE` | POSITIONAL ARGUMENTS | ID of the custom target type or fully qualified identifier for the custom target type. |
| `gcloud deploy custom-target-types delete` | `--region=REGION` | POSITIONAL ARGUMENTS | Location of the custom target type. |
| `gcloud deploy custom-target-types delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud deploy custom-target-types describe` | `CUSTOM_TARGET_TYPE` | POSITIONAL ARGUMENTS | ID of the custom target type or fully qualified identifier for the custom target type. |
| `gcloud deploy custom-target-types describe` | `--region=REGION` | POSITIONAL ARGUMENTS | Location of the custom target type. |
| `gcloud deploy custom-target-types export` | `CUSTOM_TARGET_TYPE` | POSITIONAL ARGUMENTS | ID of the custom\_target\_type or fully qualified identifier for the custom\_target\_type. |
| `gcloud deploy custom-target-types export` | `--region=REGION` | POSITIONAL ARGUMENTS | The Cloud region for the custom\_target\_type. |
| `gcloud deploy custom-target-types export` | `--destination=DESTINATION` | FLAGS | Path to a YAML file where the configuration will be exported. |
| `gcloud deploy custom-target-types get-iam-policy` | `CUSTOM_TARGET_TYPE` | POSITIONAL ARGUMENTS | ID of the custom target type or fully qualified identifier for the custom target type. |
| `gcloud deploy custom-target-types get-iam-policy` | `--region=REGION` | POSITIONAL ARGUMENTS | Location of the custom target type. |
| `gcloud deploy custom-target-types get-iam-policy` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud deploy custom-target-types get-iam-policy` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud deploy custom-target-types get-iam-policy` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud deploy custom-target-types get-iam-policy` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud deploy custom-target-types list` | `--region=REGION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud deploy custom-target-types list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud deploy custom-target-types list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud deploy custom-target-types list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud deploy custom-target-types list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud deploy custom-target-types list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud deploy custom-target-types remove-iam-policy-binding` | `CUSTOM_TARGET_TYPE` | POSITIONAL ARGUMENTS | ID of the custom target type or fully qualified identifier for the custom target type. |
| `gcloud deploy custom-target-types remove-iam-policy-binding` | `--region=REGION` | POSITIONAL ARGUMENTS | Location of the custom target type. |
| `gcloud deploy custom-target-types remove-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to remove the binding for. |
| `gcloud deploy custom-target-types remove-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | The role to remove the principal from. |
| `gcloud deploy custom-target-types remove-iam-policy-binding` | `--all` | OPTIONAL FLAGS | Remove all bindings with this role and principal, irrespective of any conditions. |
| `gcloud deploy custom-target-types remove-iam-policy-binding` | `--condition=[KEY=VALUE,...]` | OPTIONAL FLAGS | The condition of the binding that you want to remove. |
| `gcloud deploy custom-target-types remove-iam-policy-binding` | `--condition-from-file=PATH_TO_FILE` | OPTIONAL FLAGS | Path to a local JSON or YAML file that defines the condition. |
| `gcloud deploy custom-target-types set-iam-policy` | `CUSTOM_TARGET_TYPE` | POSITIONAL ARGUMENTS | ID of the custom target type or fully qualified identifier for the custom target type. |
| `gcloud deploy custom-target-types set-iam-policy` | `--region=REGION` | POSITIONAL ARGUMENTS | Location of the custom target type. |
| `gcloud deploy custom-target-types set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (IAM policy examples): the `add-iam-policy-binding` / `remove-iam-policy-binding` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and a same-named resource in another project could get the binding changed; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name). Existing resources that these examples name with fixed names (such as `my-auth-provider`) are written as placeholders (`CUSTOM_TARGET_TYPE_ID`), also in their descriptions.
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` / `export` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (IAM policy examples): the `get-iam-policy` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `test-user@gmail.com`, `test123@example.domain.com`, `domain:example.domain.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `test-user@example.com` for `test-user@gmail.com`, `SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com` for `test123@example.domain.com`, `domain:example.com` for `domain:example.domain.com`.
- Corrected from the official docs (IAM policy examples): the IAM examples in `gcloud help` use `test-user@gmail.com`, an address on a real email domain rather than a reserved example domain, so running them unchanged `add-iam-policy-binding` would grant the role to the account if it exists and `remove-iam-policy-binding` would remove a matching existing binding, revoking the account's access; the examples here use `PRINCIPAL_EMAIL` for `test-user@gmail.com` (replace it with the principal you have approval to change).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` / `get-iam-policy` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/deploy/custom-target-types (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
