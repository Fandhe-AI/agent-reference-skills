---
source: https://docs.cloud.google.com/sdk/gcloud/reference/iap/tcp/dest-groups
---

# gcloud iap tcp dest-groups

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud iap tcp dest-groups add-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`) and use placeholders for principals on real email domains; the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iap tcp dest-groups add-iam-policy-binding - add IAM policy binding
        to an IAP TCP Tunnel Destination Group resource

SYNOPSIS
    gcloud iap tcp dest-groups add-iam-policy-binding --dest-group=DEST_GROUP
        --member=PRINCIPAL --region=REGION --role=ROLE
        [--condition=[KEY=VALUE,...] | --condition-from-file=PATH_TO_FILE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Adds a policy binding to the IAM policy of an IAP TCP Tunnel Destination
    Group resource. One binding consists of a member, a role, and an optional
    condition.

EXAMPLES
    To add an IAM policy binding for the role of
    'roles/iap.tunnelResourceAccessor' for the user 'PRINCIPAL_EMAIL' in
    the group 'my-group' located in the region 'us-west1', run:

        $ gcloud iap tcp dest-groups add-iam-policy-binding \
            --member='user:PRINCIPAL_EMAIL' \
            --role='roles/iap.tunnelResourceAccessor' \
            --dest-group='my-group' --region='us-west1' \
            --project=PROJECT_ID

    To add an IAM policy binding for the role of
    'roles/iap.tunnelResourceAccessor' for all authenticated users in the group
    'my-group' located in the region 'us-west1', run:

        $ gcloud iap tcp dest-groups add-iam-policy-binding \
            --member='allAuthenticatedUsers' \
            --role='roles/iap.tunnelResourceAccessor' \
            --dest-group='my-group' --region='us-west1' \
            --project=PROJECT_ID

    To add an IAM policy binding which expires at the end of the year 2018 for
    the role of 'roles/iap.tunnelResourceAccessor' and the user
    'PRINCIPAL_EMAIL' in the group 'my-group' located in the region
    'us-west1', run:

        $ gcloud iap tcp dest-groups add-iam-policy-binding \
            --member='user:PRINCIPAL_EMAIL' \
            --role='roles/iap.tunnelResourceAccessor' \
            --condition='expression=request.time <
            timestamp("2019-01-01T00:00:00Z"),title=expires_end_of_2018,
            description=Expires at midnight on 2018-12-31' --dest-group='my-group' --region='us-west1' \
            --project=PROJECT_ID

    See https://cloud.google.com/iam/docs/managing-policies for details of
    policy role and member types.

REQUIRED FLAGS
     --dest-group=DEST_GROUP
        Name of the Destination Group.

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

     --region=REGION
        Region of the Destination Group.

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

        $ gcloud alpha iap tcp dest-groups add-iam-policy-binding

        $ gcloud beta iap tcp dest-groups add-iam-policy-binding
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud iap tcp dest-groups add-iam-policy-binding \
    --member='user:PRINCIPAL_EMAIL' \
    --role='roles/iap.tunnelResourceAccessor' \
    --condition='expression=request.time < timestamp("2019-01-01T00:00:00Z"),title=expires_end_of_2018,description=Expires at midnight on 2018-12-31' \
    --dest-group='my-group' \
    --region='us-west1' \
    --project=PROJECT_ID
```

### gcloud iap tcp dest-groups create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iap tcp dest-groups create - create the IAP TCP Destination Group
        resource

SYNOPSIS
    gcloud iap tcp dest-groups create GROUP_NAME --region=REGION
        [--fqdn-list=FQDN_LIST] [--ip-range-list=IP_RANGE_LIST]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create the IAP TCP Destination Group resource.

EXAMPLES
    To create a DestGroup with name GROUP_NAME, in region REGION in the current
    project run:

        $ gcloud iap tcp dest-groups create GROUP_NAME --region=REGION \
            --project=PROJECT_ID

    To create a DestGroup with name GROUP_NAME, in region REGION with ip ranges
    CIDR1, CIDR2 in the current project run:

        $ gcloud iap tcp dest-groups create GROUP_NAME --region=REGION \
            --ip-range-list=CIDR1,CIDR2 \
            --project=PROJECT_ID

    To create a DestGroup with name GROUP_NAME, in region REGION with fqdns
    FQDN1, FQDN2 in the current project run:

        $ gcloud iap tcp dest-groups create GROUP_NAME --region=REGION \
            --fqdn-list=FQDN1,FQDN2 \
            --project=PROJECT_ID

    To create a DestGroup with name GROUP_NAME, in region REGION with fqdns
    FQDN1, FQDN2 and ip ranges CIDR1,CIDR2 in the project PROJECT_ID run:

        $ gcloud iap tcp dest-groups create GROUP_NAME --region=REGION \
            --fqdn-list=FQDN1,FQDN2 --ip-range-list=CIDR1,CIDR2 \
            --project=PROJECT_ID

    GROUP_NAME can only contain lower-case letters (a-z) and dashes (-).

POSITIONAL ARGUMENTS
     GROUP_NAME
        Name of the Destination Group.

REQUIRED FLAGS
     --region=REGION
        Region of the Destination Group.

OPTIONAL FLAGS
     --fqdn-list=FQDN_LIST
        List of FQDNs in the Destination Group.

     --ip-range-list=IP_RANGE_LIST
        List of ip-ranges in the Destination Group.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha iap tcp dest-groups create

        $ gcloud beta iap tcp dest-groups create
```

### gcloud iap tcp dest-groups delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iap tcp dest-groups delete - delete the IAP TCP Destination Group
        resource

SYNOPSIS
    gcloud iap tcp dest-groups delete GROUP_NAME --region=REGION
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete the IAP TCP Destination Group resource.

EXAMPLES
    To delete a DestGroup with name GROUP_NAME, in region REGION in the current
    project run:

        $ gcloud iap tcp dest-groups delete DEST_GROUP_NAME --region=REGION \
            --project=PROJECT_ID

    To delete a DestGroup with name GROUP_NAME, in region REGION in the project
    PROJECT_ID run:

        $ gcloud iap tcp dest-groups delete DEST_GROUP_NAME \
            --region=REGION --project=PROJECT_ID

POSITIONAL ARGUMENTS
     GROUP_NAME
        Name of the Destination Group.

REQUIRED FLAGS
     --region=REGION
        Region of the Destination Group.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha iap tcp dest-groups delete

        $ gcloud beta iap tcp dest-groups delete
```

### gcloud iap tcp dest-groups describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iap tcp dest-groups describe - describe the IAP TCP Destination
        Group resource

SYNOPSIS
    gcloud iap tcp dest-groups describe GROUP_NAME --region=REGION
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe the IAP TCP Destination Group resource.

EXAMPLES
    To get a DestGroup with name GROUP_NAME, in region REGION in the current
    project run:

        $ gcloud iap tcp dest-groups describe DEST_GROUP_NAME --region=REGION \
            --project=PROJECT_ID

    To get a DestGroup with name GROUP_NAME, in region REGION in the project
    PROJECT run:

        $ gcloud iap tcp dest-groups describe DEST_GROUP_NAME \
            --region=REGION --project=PROJECT

POSITIONAL ARGUMENTS
     GROUP_NAME
        Name of the Destination Group.

REQUIRED FLAGS
     --region=REGION
        Region of the Destination Group.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha iap tcp dest-groups describe

        $ gcloud beta iap tcp dest-groups describe
```

### gcloud iap tcp dest-groups get-iam-policy

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iap tcp dest-groups get-iam-policy - get IAM policy for an IAP TCP
        Destination Group resource

SYNOPSIS
    gcloud iap tcp dest-groups get-iam-policy --dest-group=DEST_GROUP
        --region=REGION [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud iap tcp dest-groups get-iam-policy displays the IAM policy
    associated with an IAP TCP Destination Group resource. If formatted as
    JSON, the output can be edited and used as a policy file for
    set-iam-policy. The output includes an "etag" field identifying the version
    emitted and allowing detection of concurrent policy updates; see $ gcloud
    iap tcp dest-groups set-iam-policy for additional details.

EXAMPLES
    To get the IAM policy for the TCP Destination Group resource with name
    'my-group' and located in the region 'us-west1' within the active project,
    run:

        $ gcloud iap tcp dest-groups get-iam-policy \
            --dest-group='my-group' --region='us-west1' \
            --project=PROJECT_ID

    To get the IAM policy for the TCP Destination Group resource with name
    'my-group' and located in the region 'us-west1' within project 'project',
    run:

        $ gcloud iap tcp dest-groups get-iam-policy \
            --dest-group='my-group' --region='us-west1' --project='project'

REQUIRED FLAGS
     --dest-group=DEST_GROUP
        Name of the Destination Group.

     --region=REGION
        Region of the Destination Group.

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

        $ gcloud alpha iap tcp dest-groups get-iam-policy

        $ gcloud beta iap tcp dest-groups get-iam-policy
```

### gcloud iap tcp dest-groups list

```text
NAME
    gcloud iap tcp dest-groups list - lists the IAP TCP Destination Group
        resource

SYNOPSIS
    gcloud iap tcp dest-groups list [--region=REGION; default="-"]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Lists the IAP TCP Destination Group resource.

EXAMPLES
    To list all Destination Groups in the current project run:

        $ gcloud iap tcp dest-groups list

    To list all Destination Groups in region REGION in the current project run:

        $ gcloud iap tcp dest-groups list --region=REGION

    To limit the results returned by the server to be at most PAGE_SIZE, run:

        $ gcloud iap tcp dest-groups list --page-size=PAGE_SIZE

    To list at most 5 Destination Groups sorted alphabetically by project ID,
    run:

        $ gcloud iap tcp dest-groups list --sort-by=projectId --limit=5

    To list all Destination Groups in the project PROJECT run:

        $ gcloud iap tcp dest-groups list --project=PROJECT

    To list all Destination Groups that have cidr CIDR run:

        $ gcloud iap tcp dest-groups list --filter="cidrs=CIDR"

    To list all Destination Groups that have FQDN FQDN run:

        $ gcloud iap tcp dest-groups list --filter="fqdns=FQDN"

    To list all Destination Groups that have name NAME run:

        $ gcloud iap tcp dest-groups list --filter="name=NAME"

FLAGS
     --region=REGION; default="-"
        Region of the Destination Group, will list all regions by default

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

        $ gcloud alpha iap tcp dest-groups list

        $ gcloud beta iap tcp dest-groups list
```

### gcloud iap tcp dest-groups remove-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`) and use placeholders for principals on real email domains; the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iap tcp dest-groups remove-iam-policy-binding - remove IAM policy
        binding from an IAP TCP Destination Group resource

SYNOPSIS
    gcloud iap tcp dest-groups remove-iam-policy-binding
        --dest-group=DEST_GROUP --member=PRINCIPAL --region=REGION --role=ROLE
        [--all | --condition=[KEY=VALUE,...]
          | --condition-from-file=PATH_TO_FILE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Removes a policy binding from the IAM policy of an IAP TCP Destination
    Group resource. One binding consists of a member, a role and an optional
    condition.

EXAMPLES
    To remove an IAM policy binding for the role of
    'roles/iap.tunnelResourceAccessor' for the user 'PRINCIPAL_EMAIL' in
    the group 'my-group' located in the region 'us-west1', run:

        $ gcloud iap tcp dest-groups remove-iam-policy-binding \
            --member='user:PRINCIPAL_EMAIL' \
            --role='roles/iap.tunnelResourceAccessor' \
            --dest-group='my-group' --region='us-west1' \
            --project=PROJECT_ID

    To remove an IAM policy binding for the role of
    'roles/iap.tunnelResourceAccessor' from all authenticated users in the
    group 'my-group' located in the region 'us-west1', run:

        $ gcloud iap tcp dest-groups remove-iam-policy-binding \
            --member='allAuthenticatedUsers' \
            --role='roles/iap.tunnelResourceAccessor' \
            --dest-group='my-group' --region='us-west1' \
            --project=PROJECT_ID

    To remove an IAM policy binding which expires at the end of the year 2018
    for the role of 'roles/iap.tunnelResourceAccessor' for the user
    'PRINCIPAL_EMAIL' in the group 'my-group' located in the region
    'us-west1', run:

        $ gcloud iap tcp dest-groups remove-iam-policy-binding \
            --member='user:PRINCIPAL_EMAIL' \
            --role='roles/iap.tunnelResourceAccessor' \
            --condition='expression=request.time <
         timestamp("2019-01-01T00:00:00Z"),title=expires_end_of_2018,
         description=Expires at midnight on 2018-12-31' \
            --dest-group='my-group' --region='us-west1' \
            --project=PROJECT_ID

    To remove all IAM policy bindings regardless of the condition for the role
    of 'roles/iap.tunnelResourceAccessor' and for the user
    'PRINCIPAL_EMAIL' in the group 'my-group' located in the region
    'us-west1', run:

        $ gcloud iap tcp dest-groups remove-iam-policy-binding \
            --member='user:PRINCIPAL_EMAIL' \
            --role='roles/iap.tunnelResourceAccessor' \
            --dest-group='my-group' --region='us-west1' \
            --project=PROJECT_ID

    See https://cloud.google.com/iam/docs/managing-policies for details of
    policy role and member types.

REQUIRED FLAGS
     --dest-group=DEST_GROUP
        Name of the Destination Group.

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

     --region=REGION
        Region of the Destination Group.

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

        $ gcloud alpha iap tcp dest-groups remove-iam-policy-binding

        $ gcloud beta iap tcp dest-groups remove-iam-policy-binding
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud iap tcp dest-groups remove-iam-policy-binding \
    --member='user:PRINCIPAL_EMAIL' \
    --role='roles/iap.tunnelResourceAccessor' \
    --condition='expression=request.time < timestamp("2019-01-01T00:00:00Z"),title=expires_end_of_2018,description=Expires at midnight on 2018-12-31' \
    --dest-group='my-group' \
    --region='us-west1' \
    --project=PROJECT_ID
```

### gcloud iap tcp dest-groups set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` examples are removed because they replace the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iap tcp dest-groups set-iam-policy - set the IAM policy for an IAP
        TCP Destination Group resource

SYNOPSIS
    gcloud iap tcp dest-groups set-iam-policy POLICY_FILE
        --dest-group=DEST_GROUP --region=REGION [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command replaces the existing IAM policy for an IAP TCP Destination
    Group resource, given a file encoded in JSON or YAML that contains the IAM
    policy. If the given policy file specifies an "etag" value, then the
    replacement will succeed only if the policy already in place matches that
    etag. (An etag obtained via $ gcloud iap tcp dest-groups get-iam-policy
    will prevent the replacement if the policy for the resource has been
    subsequently updated.) A policy file that does not contain an etag value
    will replace any existing policy for the resource.

POSITIONAL ARGUMENTS
     POLICY_FILE
        JSON or YAML file containing the IAM policy.

REQUIRED FLAGS
     --dest-group=DEST_GROUP
        Name of the Destination Group.

     --region=REGION
        Region of the Destination Group.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha iap tcp dest-groups set-iam-policy

        $ gcloud beta iap tcp dest-groups set-iam-policy
```

### gcloud iap tcp dest-groups update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iap tcp dest-groups update - update the IAP TCP Destination Group
        resource

SYNOPSIS
    gcloud iap tcp dest-groups update GROUP_NAME --region=REGION
        (--fqdn-list=FQDN_LIST --ip-range-list=IP_RANGE_LIST)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update the IAP TCP Destination Group resource.

EXAMPLES
    To update a DestGroup with name GROUP_NAME, in region REGION with ip ranges
    CIDR1, CIDR2 in the current project run:

        $ gcloud iap tcp dest-groups update DEST_GROUP_NAME \
            --region=REGION --ip-range-list=CIDR1,CIDR2 \
            --project=PROJECT_ID

    To update a DestGroup with name GROUP_NAME, in region REGION with fqdns
    FQDN1, FQDN2 in the current project run:

        $ gcloud iap tcp dest-groups update DEST_GROUP_NAME \
            --region=REGION --fqdn-list=FQDN1,FQDN2 \
            --project=PROJECT_ID

    To update a DestGroup with name GROUP_NAME, in region REGION with fqdns
    FQDN1, FQDN2 and ip ranges CIDR1, CIDR2 in the project PROJECT_ID run:

        $ gcloud iap tcp dest-groups update DEST_GROUP_NAME \
            --region=REGION --fqdn-list=FQDN1,FQDN2 \
            --ip-range-list=CIDR1,CIDR2 --project=PROJECT_ID

    To clear the fqdn list in a DestGroup with name GROUP_NAME, in region
    REGION in the current project run:

        $ gcloud iap tcp dest-groups update DEST_GROUP_NAME \
            --region=REGION --fqdn-list="" \
            --project=PROJECT_ID

    To clear the ip range list in a DestGroup with name GROUP_NAME, in region
    REGION in the current project run:

        $ gcloud iap tcp dest-groups update DEST_GROUP_NAME \
            --region=REGION --ip-range-list="" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     GROUP_NAME
        Name of the Destination Group.

REQUIRED FLAGS
     --region=REGION
        Region of the Destination Group.

     At least one of these must be specified:

       --fqdn-list=FQDN_LIST
          List of FQDNs in the Destination Group.

       --ip-range-list=IP_RANGE_LIST
          List of ip-ranges in the Destination Group.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha iap tcp dest-groups update

        $ gcloud beta iap tcp dest-groups update
```

### gcloud beta iap tcp dest-groups add-iam-policy-binding

```text
NAME
    gcloud beta iap tcp dest-groups add-iam-policy-binding - add IAM policy
        binding to an IAP TCP Tunnel Destination Group resource

SYNOPSIS
    gcloud beta iap tcp dest-groups add-iam-policy-binding
        --dest-group=DEST_GROUP --member=PRINCIPAL --region=REGION --role=ROLE
        [--condition=[KEY=VALUE,...] | --condition-from-file=PATH_TO_FILE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta iap tcp dest-groups create

```text
NAME
    gcloud beta iap tcp dest-groups create - create the IAP TCP Destination
        Group resource

SYNOPSIS
    gcloud beta iap tcp dest-groups create GROUP_NAME --region=REGION
        [--fqdn-list=FQDN_LIST] [--ip-range-list=IP_RANGE_LIST]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta iap tcp dest-groups delete

```text
NAME
    gcloud beta iap tcp dest-groups delete - delete the IAP TCP Destination
        Group resource

SYNOPSIS
    gcloud beta iap tcp dest-groups delete GROUP_NAME --region=REGION
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta iap tcp dest-groups describe

```text
NAME
    gcloud beta iap tcp dest-groups describe - describe the IAP TCP Destination
        Group resource

SYNOPSIS
    gcloud beta iap tcp dest-groups describe GROUP_NAME --region=REGION
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta iap tcp dest-groups get-iam-policy

```text
NAME
    gcloud beta iap tcp dest-groups get-iam-policy - get IAM policy for an IAP
        TCP Destination Group resource

SYNOPSIS
    gcloud beta iap tcp dest-groups get-iam-policy --dest-group=DEST_GROUP
        --region=REGION [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta iap tcp dest-groups list

```text
NAME
    gcloud beta iap tcp dest-groups list - lists the IAP TCP Destination Group
        resource

SYNOPSIS
    gcloud beta iap tcp dest-groups list [--region=REGION; default="-"]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta iap tcp dest-groups remove-iam-policy-binding

```text
NAME
    gcloud beta iap tcp dest-groups remove-iam-policy-binding - remove IAM
        policy binding from an IAP TCP Destination Group resource

SYNOPSIS
    gcloud beta iap tcp dest-groups remove-iam-policy-binding
        --dest-group=DEST_GROUP --member=PRINCIPAL --region=REGION --role=ROLE
        [--all | --condition=[KEY=VALUE,...]
          | --condition-from-file=PATH_TO_FILE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta iap tcp dest-groups set-iam-policy

```text
NAME
    gcloud beta iap tcp dest-groups set-iam-policy - set the IAM policy for an
        IAP TCP Destination Group resource

SYNOPSIS
    gcloud beta iap tcp dest-groups set-iam-policy POLICY_FILE
        --dest-group=DEST_GROUP --region=REGION [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta iap tcp dest-groups update

```text
NAME
    gcloud beta iap tcp dest-groups update - update the IAP TCP Destination
        Group resource

SYNOPSIS
    gcloud beta iap tcp dest-groups update GROUP_NAME --region=REGION
        (--fqdn-list=FQDN_LIST --ip-range-list=IP_RANGE_LIST)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iap tcp dest-groups add-iam-policy-binding

```text
NAME
    gcloud alpha iap tcp dest-groups add-iam-policy-binding - add IAM policy
        binding to an IAP TCP Tunnel Destination Group resource

SYNOPSIS
    gcloud alpha iap tcp dest-groups add-iam-policy-binding
        --dest-group=DEST_GROUP --member=PRINCIPAL --region=REGION --role=ROLE
        [--condition=[KEY=VALUE,...] | --condition-from-file=PATH_TO_FILE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iap tcp dest-groups create

```text
NAME
    gcloud alpha iap tcp dest-groups create - create the IAP TCP Destination
        Group resource

SYNOPSIS
    gcloud alpha iap tcp dest-groups create GROUP_NAME --region=REGION
        [--fqdn-list=FQDN_LIST] [--ip-range-list=IP_RANGE_LIST]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iap tcp dest-groups delete

```text
NAME
    gcloud alpha iap tcp dest-groups delete - delete the IAP TCP Destination
        Group resource

SYNOPSIS
    gcloud alpha iap tcp dest-groups delete GROUP_NAME --region=REGION
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iap tcp dest-groups describe

```text
NAME
    gcloud alpha iap tcp dest-groups describe - describe the IAP TCP
        Destination Group resource

SYNOPSIS
    gcloud alpha iap tcp dest-groups describe GROUP_NAME --region=REGION
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iap tcp dest-groups get-iam-policy

```text
NAME
    gcloud alpha iap tcp dest-groups get-iam-policy - get IAM policy for an IAP
        TCP Destination Group resource

SYNOPSIS
    gcloud alpha iap tcp dest-groups get-iam-policy --dest-group=DEST_GROUP
        --region=REGION [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iap tcp dest-groups list

```text
NAME
    gcloud alpha iap tcp dest-groups list - lists the IAP TCP Destination Group
        resource

SYNOPSIS
    gcloud alpha iap tcp dest-groups list [--region=REGION; default="-"]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iap tcp dest-groups remove-iam-policy-binding

```text
NAME
    gcloud alpha iap tcp dest-groups remove-iam-policy-binding - remove IAM
        policy binding from an IAP TCP Destination Group resource

SYNOPSIS
    gcloud alpha iap tcp dest-groups remove-iam-policy-binding
        --dest-group=DEST_GROUP --member=PRINCIPAL --region=REGION --role=ROLE
        [--all | --condition=[KEY=VALUE,...]
          | --condition-from-file=PATH_TO_FILE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iap tcp dest-groups set-iam-policy

```text
NAME
    gcloud alpha iap tcp dest-groups set-iam-policy - set the IAM policy for an
        IAP TCP Destination Group resource

SYNOPSIS
    gcloud alpha iap tcp dest-groups set-iam-policy POLICY_FILE
        --dest-group=DEST_GROUP --region=REGION [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iap tcp dest-groups update

```text
NAME
    gcloud alpha iap tcp dest-groups update - update the IAP TCP Destination
        Group resource

SYNOPSIS
    gcloud alpha iap tcp dest-groups update GROUP_NAME --region=REGION
        (--fqdn-list=FQDN_LIST --ip-range-list=IP_RANGE_LIST)
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud iap tcp dest-groups add-iam-policy-binding` | `--dest-group=DEST_GROUP` | REQUIRED FLAGS | Name of the Destination Group. |
| `gcloud iap tcp dest-groups add-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to add the binding for. |
| `gcloud iap tcp dest-groups add-iam-policy-binding` | `--region=REGION` | REQUIRED FLAGS | Region of the Destination Group. |
| `gcloud iap tcp dest-groups add-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | Role name to assign to the principal. |
| `gcloud iap tcp dest-groups add-iam-policy-binding` | `--condition=[KEY=VALUE,...]` | OPTIONAL FLAGS | A condition to include in the binding. |
| `gcloud iap tcp dest-groups add-iam-policy-binding` | `--condition-from-file=PATH_TO_FILE` | OPTIONAL FLAGS | Path to a local JSON or YAML file that defines the condition. |
| `gcloud iap tcp dest-groups create` | `GROUP_NAME` | POSITIONAL ARGUMENTS | Name of the Destination Group. |
| `gcloud iap tcp dest-groups create` | `--region=REGION` | REQUIRED FLAGS | Region of the Destination Group. |
| `gcloud iap tcp dest-groups create` | `--fqdn-list=FQDN_LIST` | OPTIONAL FLAGS | List of FQDNs in the Destination Group. |
| `gcloud iap tcp dest-groups create` | `--ip-range-list=IP_RANGE_LIST` | OPTIONAL FLAGS | List of ip-ranges in the Destination Group. |
| `gcloud iap tcp dest-groups delete` | `GROUP_NAME` | POSITIONAL ARGUMENTS | Name of the Destination Group. |
| `gcloud iap tcp dest-groups delete` | `--region=REGION` | REQUIRED FLAGS | Region of the Destination Group. |
| `gcloud iap tcp dest-groups describe` | `GROUP_NAME` | POSITIONAL ARGUMENTS | Name of the Destination Group. |
| `gcloud iap tcp dest-groups describe` | `--region=REGION` | REQUIRED FLAGS | Region of the Destination Group. |
| `gcloud iap tcp dest-groups get-iam-policy` | `--dest-group=DEST_GROUP` | REQUIRED FLAGS | Name of the Destination Group. |
| `gcloud iap tcp dest-groups get-iam-policy` | `--region=REGION` | REQUIRED FLAGS | Region of the Destination Group. |
| `gcloud iap tcp dest-groups get-iam-policy` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud iap tcp dest-groups get-iam-policy` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud iap tcp dest-groups get-iam-policy` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud iap tcp dest-groups get-iam-policy` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud iap tcp dest-groups list` | `--region=REGION` | FLAGS | Region of the Destination Group, will list all regions by default. Default: "-". |
| `gcloud iap tcp dest-groups list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud iap tcp dest-groups list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud iap tcp dest-groups list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud iap tcp dest-groups list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud iap tcp dest-groups remove-iam-policy-binding` | `--dest-group=DEST_GROUP` | REQUIRED FLAGS | Name of the Destination Group. |
| `gcloud iap tcp dest-groups remove-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to remove the binding for. |
| `gcloud iap tcp dest-groups remove-iam-policy-binding` | `--region=REGION` | REQUIRED FLAGS | Region of the Destination Group. |
| `gcloud iap tcp dest-groups remove-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | The role to remove the principal from. |
| `gcloud iap tcp dest-groups remove-iam-policy-binding` | `--all` | OPTIONAL FLAGS | Remove all bindings with this role and principal, irrespective of any conditions. |
| `gcloud iap tcp dest-groups remove-iam-policy-binding` | `--condition=[KEY=VALUE,...]` | OPTIONAL FLAGS | The condition of the binding that you want to remove. |
| `gcloud iap tcp dest-groups remove-iam-policy-binding` | `--condition-from-file=PATH_TO_FILE` | OPTIONAL FLAGS | Path to a local JSON or YAML file that defines the condition. |
| `gcloud iap tcp dest-groups set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | JSON or YAML file containing the IAM policy. |
| `gcloud iap tcp dest-groups set-iam-policy` | `--dest-group=DEST_GROUP` | REQUIRED FLAGS | Name of the Destination Group. |
| `gcloud iap tcp dest-groups set-iam-policy` | `--region=REGION` | REQUIRED FLAGS | Region of the Destination Group. |
| `gcloud iap tcp dest-groups update` | `GROUP_NAME` | POSITIONAL ARGUMENTS | Name of the Destination Group. |
| `gcloud iap tcp dest-groups update` | `--region=REGION` | REQUIRED FLAGS | Region of the Destination Group. |
| `gcloud iap tcp dest-groups update` | `--fqdn-list=FQDN_LIST` | REQUIRED FLAGS | List of FQDNs in the Destination Group. |
| `gcloud iap tcp dest-groups update` | `--ip-range-list=IP_RANGE_LIST` | REQUIRED FLAGS | List of ip-ranges in the Destination Group. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (IAM policy examples): the `add-iam-policy-binding` / `remove-iam-policy-binding` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and a same-named resource in another project could get the binding changed; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (IAM policy examples): the `get-iam-policy` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `test-user@gmail.com`, `test123@example.domain.com`, `domain:example.domain.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `test-user@example.com` for `test-user@gmail.com`, `SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com` for `test123@example.domain.com`, `domain:example.com` for `domain:example.domain.com`.
- Corrected from the official docs (IAM policy examples): the IAM examples in `gcloud help` use `test-user@gmail.com`, an address on a real email domain rather than a reserved example domain, so running them unchanged `add-iam-policy-binding` would grant the role to the account if it exists and `remove-iam-policy-binding` would remove a matching existing binding, revoking the account's access; the examples here use `PRINCIPAL_EMAIL` for `test-user@gmail.com` (replace it with the principal you have approval to change).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (the help text above omits `--all` and differs from the help only where marked Adapted; the form below adds `--all`): the `remove-iam-policy-binding` example introduced as "To remove all IAM policy bindings regardless of the condition" omits `--all`; the flag that does this is `--all` ("Remove all bindings with this role and principal, irrespective of any conditions."). Adapted (not in the official docs): `gcloud iap tcp dest-groups remove-iam-policy-binding --member='user:PRINCIPAL_EMAIL' --role='roles/iap.tunnelResourceAccessor' --dest-group='my-group' --region='us-west1' --all --project=PROJECT_ID`.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the help wraps the `--condition` value after `title=expires_end_of_2018,`, so the joined value has a space before `description=`; gcloud 593.0.0 rejects it ("argument --condition: valid keys are [None, description, expression, title]; received: description"). The runnable form removes the space.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/iap/tcp/dest-groups (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
