---
source: https://docs.cloud.google.com/sdk/gcloud/reference/network-connectivity/hubs/groups
---

# gcloud network-connectivity hubs groups

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud network-connectivity hubs groups add-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains and name the existing resources with placeholders (`GROUP_ID`), also in their descriptions; the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-connectivity hubs groups add-iam-policy-binding - add an IAM
        policy binding to the IAM policy of a group resource

SYNOPSIS
    gcloud network-connectivity hubs groups add-iam-policy-binding
        (GROUP : --hub=HUB) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Add an IAM policy binding to the IAM policy of a group resource. One
    binding consists of a member, a role, and an optional condition.

EXAMPLES
    To grant a user the roles/networkconnectivity.groupUser role on the group
    called GROUP_ID in the hub called my-hub', run the following command:

        $ gcloud network-connectivity hubs groups add-iam-policy-binding \
            GROUP_ID --member="user:PRINCIPAL_EMAIL" \
            --role="roles/networkconnectivity.groupUser" --hub="my-hub" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Group resource - The group that you want to update. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument group on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       GROUP
          ID of the group or fully qualified identifier for the group.

          To set the group attribute:
          + provide the argument group on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --hub=HUB
          Id of the hub.

          To set the hub attribute:
          + provide the argument group on the command line with a fully
            specified name;
          + provide the argument --hub on the command line.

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

API REFERENCE
    This command uses the networkconnectivity/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/network-connectivity/docs/reference/networkconnectivity/rest

NOTES
    This variant is also available:

        $ gcloud beta network-connectivity hubs groups add-iam-policy-binding
```

### gcloud network-connectivity hubs groups describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`GROUP_ID`), and adds `--hub=HUB`, which the SYNOPSIS requires with the short ID, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-connectivity hubs groups describe - describe a group

SYNOPSIS
    gcloud network-connectivity hubs groups describe (GROUP : --hub=HUB)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Retrieve and display details about a group.

EXAMPLES
    To display details about a group named GROUP_ID, run:

        $ gcloud network-connectivity hubs groups describe GROUP_ID \
            --project=PROJECT_ID \
            --hub=HUB

POSITIONAL ARGUMENTS
     Group resource - Name of the group to describe. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument group on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       GROUP
          ID of the group or fully qualified identifier for the group.

          To set the group attribute:
          + provide the argument group on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --hub=HUB
          Id of the hub.

          To set the hub attribute:
          + provide the argument group on the command line with a fully
            specified name;
          + provide the argument --hub on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the networkconnectivity/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/network-connectivity/docs/reference/networkconnectivity/rest

NOTES
    This variant is also available:

        $ gcloud beta network-connectivity hubs groups describe
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud network-connectivity hubs groups describe GROUP_ID \
    --hub=HUB_ID \
    --project=PROJECT_ID
```

### gcloud network-connectivity hubs groups get-iam-policy

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the `get-iam-policy` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`GROUP_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-connectivity hubs groups get-iam-policy - get the IAM policy
        for a group resource

SYNOPSIS
    gcloud network-connectivity hubs groups get-iam-policy (GROUP : --hub=HUB)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get the IAM policy of a group. If formatted as JSON, the output can be
    edited and used as a policy file for set-iam-policy.

EXAMPLES
    To get the IAM policy for a group named GROUP_ID in the hub named my-hub,
    run:

        $ gcloud network-connectivity hubs groups get-iam-policy GROUP_ID \
            --hub="my-hub" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Group resource - The group for which you want the IAM policy. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument group on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       GROUP
          ID of the group or fully qualified identifier for the group.

          To set the group attribute:
          + provide the argument group on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --hub=HUB
          Id of the hub.

          To set the hub attribute:
          + provide the argument group on the command line with a fully
            specified name;
          + provide the argument --hub on the command line.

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
    This command uses the networkconnectivity/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/network-connectivity/docs/reference/networkconnectivity/rest

NOTES
    This variant is also available:

        $ gcloud beta network-connectivity hubs groups get-iam-policy
```

### gcloud network-connectivity hubs groups list

```text
NAME
    gcloud network-connectivity hubs groups list - list groups

SYNOPSIS
    gcloud network-connectivity hubs groups list [--hub=HUB]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Retrieve and display a list of all groups in the specified hub.

EXAMPLES
    To list all groups across all hubs, run:

        $ gcloud network-connectivity hubs groups list --hub=-

    To list all groups in hub my-hub, run:

        $ gcloud network-connectivity hubs groups list --hub=my-hub

FLAGS
     Hub resource - Parent hub of the groups to display. This represents a
     Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument --hub on the command line with a fully specified
        name;
      * if hub is empty, will use the wildcard '-' to indicate all hubs with
        a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --hub=HUB
        ID of the hub or fully qualified identifier for the hub.

        To set the hub attribute:
        * provide the argument --hub on the command line;
        * if hub is empty, will use the wildcard '-' to indicate all hubs.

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
    This command uses the networkconnectivity/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/network-connectivity/docs/reference/networkconnectivity/rest

NOTES
    This variant is also available:

        $ gcloud beta network-connectivity hubs groups list
```

### gcloud network-connectivity hubs groups remove-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains and name the existing resources with placeholders (`GROUP_ID`), also in their descriptions; the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-connectivity hubs groups remove-iam-policy-binding - remove
        an IAM policy binding from the IAM policy of a group resource

SYNOPSIS
    gcloud network-connectivity hubs groups remove-iam-policy-binding
        (GROUP : --hub=HUB) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Remove an IAM policy binding from the IAM policy of a group resource.

EXAMPLES
    To remove the roles/networkconnectivity.groupUser role from a user of the
    group GROUP_ID in the hub my-hub, run:

        $ gcloud network-connectivity hubs groups \
            remove-iam-policy-binding GROUP_ID \
            --member="user:PRINCIPAL_EMAIL" \
            --role="roles/networkconnectivity.groupUser" --hub="my-hub" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Group resource - The group that you want to update. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument group on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       GROUP
          ID of the group or fully qualified identifier for the group.

          To set the group attribute:
          + provide the argument group on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --hub=HUB
          Id of the hub.

          To set the hub attribute:
          + provide the argument group on the command line with a fully
            specified name;
          + provide the argument --hub on the command line.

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

API REFERENCE
    This command uses the networkconnectivity/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/network-connectivity/docs/reference/networkconnectivity/rest

NOTES
    This variant is also available:

        $ gcloud beta network-connectivity hubs groups \
            remove-iam-policy-binding
```

### gcloud network-connectivity hubs groups set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-connectivity hubs groups set-iam-policy - set the IAM policy
        of a group resource

SYNOPSIS
    gcloud network-connectivity hubs groups set-iam-policy (GROUP : --hub=HUB)
        POLICY_FILE [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Replace the existing IAM policy of a group resource with a policy encoded
    in a JSON or YAML file.

POSITIONAL ARGUMENTS
     Group resource - The hub for which to set the IAM policy. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument group on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       GROUP
          ID of the group or fully qualified identifier for the group.

          To set the group attribute:
          + provide the argument group on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --hub=HUB
          Id of the hub.

          To set the hub attribute:
          + provide the argument group on the command line with a fully
            specified name;
          + provide the argument --hub on the command line.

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
    This command uses the networkconnectivity/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/network-connectivity/docs/reference/networkconnectivity/rest

NOTES
    This variant is also available:

        $ gcloud beta network-connectivity hubs groups set-iam-policy
```

Adapted (not in the official docs): read-only example in place of the removed `set-iam-policy` example; it shows the current IAM policy of the same resource and changes nothing (see Notes).

```bash
gcloud network-connectivity hubs groups get-iam-policy GROUP_ID \
    --hub="my-hub" \
    --project=PROJECT_ID
```

### gcloud network-connectivity hubs groups update

Adapted (not in the official docs): in this help text, the `--clear-labels` examples in the flag descriptions add the arguments that the SYNOPSIS requires and the target project (`GROUP_ID --hub=HUB --project=PROJECT_ID`); the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`GROUP_ID`, `HUB_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-connectivity hubs groups update - update a group

SYNOPSIS
    gcloud network-connectivity hubs groups update (GROUP : --hub=HUB)
        [--async] [--description=DESCRIPTION] [--update-labels=[KEY=VALUE,...]]
        [--add-auto-accept-projects=[AUTO-ACCEPT-PROJECTS,...]
          | --clear-auto-accept-projects
          | --remove-auto-accept-projects=[AUTO-ACCEPT-PROJECTS,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update the details of a group.

EXAMPLES
    To update the description of a group named GROUP_ID, in the hub HUB_ID,
    run:

        $ gcloud network-connectivity hubs groups update GROUP_ID \
            --hub=HUB_ID --description="new group description" \
            --project=PROJECT_ID

    To add the project my-project to the auto-accept list of a group named
    GROUP_ID in the hub HUB_ID, run:

        $ gcloud network-connectivity hubs groups update GROUP_ID \
            --hub=HUB_ID --add-auto-accept-projects=my-project \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Group resource - Name of the group to update. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument group on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       GROUP
          ID of the group or fully qualified identifier for the group.

          To set the group attribute:
          + provide the argument group on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --hub=HUB
          The hub Id.

          To set the hub attribute:
          + provide the argument group on the command line with a fully
            specified name;
          + provide the argument --hub on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        New description of the group.

     --update-labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to update. If a label exists, its value
        is modified. Otherwise, a new label is created.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     These flags modify the member auto-accept projects of this group. This
     controls the list of project ids or project numbers for which auto-accept
     is enabled for the group.

     At most one of these can be specified:

       --add-auto-accept-projects=[AUTO-ACCEPT-PROJECTS,...]
          Append the given values to the current auto-accept projects.

       --clear-auto-accept-projects
          Empty the current auto-accept projects.

       --remove-auto-accept-projects=[AUTO-ACCEPT-PROJECTS,...]
          Remove the given values from the current auto-accept projects.

     At most one of these can be specified:

       --clear-labels
          Remove all labels. If --update-labels is also specified then
          --clear-labels is applied first.

          For example, to remove all labels:

              $ gcloud network-connectivity hubs groups update GROUP_ID --hub=HUB --project=PROJECT_ID --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud network-connectivity hubs groups update GROUP_ID --hub=HUB --project=PROJECT_ID --clear-labels \
                --update-labels foo=bar,baz=qux

       --remove-labels=[KEY,...]
          List of label keys to remove. If a label does not exist it is
          silently ignored. If --update-labels is also specified then
          --update-labels is applied first.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the networkconnectivity/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/network-connectivity/docs/reference/networkconnectivity/rest

NOTES
    This variant is also available:

        $ gcloud beta network-connectivity hubs groups update
```

### gcloud beta network-connectivity hubs groups add-iam-policy-binding

```text
NAME
    gcloud beta network-connectivity hubs groups add-iam-policy-binding - add
        an IAM policy binding to the IAM policy of a group resource

SYNOPSIS
    gcloud beta network-connectivity hubs groups add-iam-policy-binding
        (GROUP : --hub=HUB) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-connectivity hubs groups describe

```text
NAME
    gcloud beta network-connectivity hubs groups describe - describe a group

SYNOPSIS
    gcloud beta network-connectivity hubs groups describe (GROUP : --hub=HUB)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-connectivity hubs groups get-iam-policy

```text
NAME
    gcloud beta network-connectivity hubs groups get-iam-policy - get the IAM
        policy for a group resource

SYNOPSIS
    gcloud beta network-connectivity hubs groups get-iam-policy
        (GROUP : --hub=HUB) [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-connectivity hubs groups list

```text
NAME
    gcloud beta network-connectivity hubs groups list - list groups

SYNOPSIS
    gcloud beta network-connectivity hubs groups list [--hub=HUB]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-connectivity hubs groups remove-iam-policy-binding

```text
NAME
    gcloud beta network-connectivity hubs groups remove-iam-policy-binding -
        remove an IAM policy binding from the IAM policy of a group resource

SYNOPSIS
    gcloud beta network-connectivity hubs groups remove-iam-policy-binding
        (GROUP : --hub=HUB) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-connectivity hubs groups set-iam-policy

```text
NAME
    gcloud beta network-connectivity hubs groups set-iam-policy - set the IAM
        policy of a group resource

SYNOPSIS
    gcloud beta network-connectivity hubs groups set-iam-policy
        (GROUP : --hub=HUB) POLICY_FILE [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-connectivity hubs groups update

```text
NAME
    gcloud beta network-connectivity hubs groups update - update a group

SYNOPSIS
    gcloud beta network-connectivity hubs groups update (GROUP : --hub=HUB)
        [--async] [--description=DESCRIPTION] [--update-labels=[KEY=VALUE,...]]
        [--add-auto-accept-projects=[AUTO-ACCEPT-PROJECTS,...]
          | --clear-auto-accept-projects
          | --remove-auto-accept-projects=[AUTO-ACCEPT-PROJECTS,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud network-connectivity hubs groups add-iam-policy-binding` | `GROUP` | POSITIONAL ARGUMENTS | ID of the group or fully qualified identifier for the group. |
| `gcloud network-connectivity hubs groups add-iam-policy-binding` | `--hub=HUB` | POSITIONAL ARGUMENTS | Id of the hub. |
| `gcloud network-connectivity hubs groups add-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to add the binding for. |
| `gcloud network-connectivity hubs groups add-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | Role name to assign to the principal. |
| `gcloud network-connectivity hubs groups describe` | `GROUP` | POSITIONAL ARGUMENTS | ID of the group or fully qualified identifier for the group. |
| `gcloud network-connectivity hubs groups describe` | `--hub=HUB` | POSITIONAL ARGUMENTS | Id of the hub. |
| `gcloud network-connectivity hubs groups get-iam-policy` | `GROUP` | POSITIONAL ARGUMENTS | ID of the group or fully qualified identifier for the group. |
| `gcloud network-connectivity hubs groups get-iam-policy` | `--hub=HUB` | POSITIONAL ARGUMENTS | Id of the hub. |
| `gcloud network-connectivity hubs groups get-iam-policy` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud network-connectivity hubs groups get-iam-policy` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud network-connectivity hubs groups get-iam-policy` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud network-connectivity hubs groups get-iam-policy` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud network-connectivity hubs groups list` | `--hub=HUB` | FLAGS | ID of the hub or fully qualified identifier for the hub. |
| `gcloud network-connectivity hubs groups list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud network-connectivity hubs groups list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud network-connectivity hubs groups list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud network-connectivity hubs groups list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud network-connectivity hubs groups remove-iam-policy-binding` | `GROUP` | POSITIONAL ARGUMENTS | ID of the group or fully qualified identifier for the group. |
| `gcloud network-connectivity hubs groups remove-iam-policy-binding` | `--hub=HUB` | POSITIONAL ARGUMENTS | Id of the hub. |
| `gcloud network-connectivity hubs groups remove-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to remove the binding for. |
| `gcloud network-connectivity hubs groups remove-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | The role to remove the principal from. |
| `gcloud network-connectivity hubs groups set-iam-policy` | `GROUP` | POSITIONAL ARGUMENTS | ID of the group or fully qualified identifier for the group. |
| `gcloud network-connectivity hubs groups set-iam-policy` | `--hub=HUB` | POSITIONAL ARGUMENTS | Id of the hub. |
| `gcloud network-connectivity hubs groups set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |
| `gcloud network-connectivity hubs groups update` | `GROUP` | POSITIONAL ARGUMENTS | ID of the group or fully qualified identifier for the group. |
| `gcloud network-connectivity hubs groups update` | `--hub=HUB` | POSITIONAL ARGUMENTS | The hub Id. |
| `gcloud network-connectivity hubs groups update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-connectivity hubs groups update` | `--description=DESCRIPTION` | FLAGS | New description of the group. |
| `gcloud network-connectivity hubs groups update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud network-connectivity hubs groups update` | `--add-auto-accept-projects=[AUTO-ACCEPT-PROJECTS,...]` | FLAGS | Append the given values to the current auto-accept projects. |
| `gcloud network-connectivity hubs groups update` | `--clear-auto-accept-projects` | FLAGS | Empty the current auto-accept projects. |
| `gcloud network-connectivity hubs groups update` | `--remove-auto-accept-projects=[AUTO-ACCEPT-PROJECTS,...]` | FLAGS | Remove the given values from the current auto-accept projects. |
| `gcloud network-connectivity hubs groups update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud network-connectivity hubs groups update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (IAM policy examples): the `add-iam-policy-binding` / `remove-iam-policy-binding` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and a same-named resource in another project could get the binding changed; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name). Existing resources that these examples name with fixed names (such as `my-auth-provider`) are written as placeholders (`GROUP_ID`), also in their descriptions.
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`GROUP_ID`, `HUB_ID`), also in their descriptions.
- Corrected from the official docs (IAM policy examples): the `get-iam-policy` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud network-connectivity hubs groups update` (added: `GROUP_ID --hub=HUB --project=PROJECT_ID`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `test-user@gmail.com`, `test123@example.domain.com`, `domain:example.domain.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `test-user@example.com` for `test-user@gmail.com`, `SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com` for `test123@example.domain.com`, `domain:example.com` for `domain:example.domain.com`.
- Corrected from the official docs (IAM policy examples): the IAM examples in `gcloud help` use `username@gmail.com`, an address on a real email domain rather than a reserved example domain, so running them unchanged `add-iam-policy-binding` would grant the role to the account if it exists and `remove-iam-policy-binding` would remove a matching existing binding, revoking the account's access; the examples here use `PRINCIPAL_EMAIL` for `username@gmail.com` (replace it with the principal you have approval to change).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` / `get-iam-policy` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it. Those that omit the `--hub` that the SYNOPSIS requires with the short ID (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--hub=HUB`.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `describe` example omits `--hub`, which the SYNOPSIS requires for the resource (no property sets it); gcloud 593.0.0 fails with "Failed to find attribute [hub]" without it, so the runnable form adds `--hub=HUB_ID`, the hub placeholder of the other examples on this page.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/network-connectivity/hubs/groups (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
