---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/interconnects/attachments/groups
---

# gcloud compute interconnects attachments groups

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute interconnects attachments groups add-members

Adapted (not in the official docs): in this help text, the `add-members` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute interconnects attachments groups add-members - add member
        interconnect attachments to a Compute Engine interconnect attachment
        group

SYNOPSIS
    gcloud compute interconnects attachments groups add-members NAME
        --attachments=[INTERCONNECT_ATTACHMENT,...] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute interconnects attachments groups add-members is used to add
    member interconnect attachments to an interconnect attachment group.

    For an example, refer to the EXAMPLES section below.

EXAMPLES
    To add attachment-1 and attachment-2 to interconnect attachment group
    example-attachment-group, run:

        $ gcloud compute interconnects attachments groups add-members \
            example-attachment-group \
            --attachments=region-1/attachment-1,region-2/attachment-2 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the interconnect attachment group to update.

REQUIRED FLAGS
     --attachments=[INTERCONNECT_ATTACHMENT,...]
        Member interconnect attachments to add to or remove from the
        interconnect attachment group.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute interconnects attachments groups add-members

        $ gcloud beta compute interconnects attachments groups add-members
```

### gcloud compute interconnects attachments groups create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute interconnects attachments groups create - create a Compute
        Engine interconnect attachment group

SYNOPSIS
    gcloud compute interconnects attachments groups create NAME
        --intended-availability-sla=INTENDED_AVAILABILITY_SLA
        [--attachments=[INTERCONNECT_ATTACHMENT,...]]
        [--description=DESCRIPTION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute interconnects attachments groups create is used to create
    interconnect attachment groups. An interconnect attachment group connects a
    set of redundant interconnect attachments between Google and the customer.

    For an example, refer to the EXAMPLES section below.

EXAMPLES
    To create an interconnect attachment group capable of PRODUCTION_CRITICAL,
    run:

        $ gcloud compute interconnects attachments groups create \
            example-attachment-group \
            --intended-availability-sla=PRODUCTION_CRITICAL \
            --description="Example interconnect attachment group" \
            --project=PROJECT_ID

    It is easy to add members to an existing interconnect attachment group
    after creation using the add-members command.

    To create an interconnect attachment group capable of
    PRODUCTION_NON_CRITICAL, with two members at creation time, run:

        $ gcloud compute interconnects attachments groups create \
            example-attachment-group \
            --intended-availability-sla=PRODUCTION_NON_CRITICAL \
            --attachments=region-1/attachment-1,region-2/attachment-2 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the interconnect attachment group to create.

REQUIRED FLAGS
     --intended-availability-sla=INTENDED_AVAILABILITY_SLA
        The availability SLA that the user intends this group to support.

OPTIONAL FLAGS
     --attachments=[INTERCONNECT_ATTACHMENT,...]
        Member interconnect attachments to add to the interconnect attachment
        group initially.

     --description=DESCRIPTION
        An optional, textual description for the interconnect attachment group.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute interconnects attachments groups create

        $ gcloud beta compute interconnects attachments groups create
```

### gcloud compute interconnects attachments groups delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute interconnects attachments groups delete - delete Compute
        Engine interconnect attachment groups

SYNOPSIS
    gcloud compute interconnects attachments groups delete NAME [NAME ...]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute interconnects attachments groups delete is used to delete
    interconnect attachment groups.

    For an example, refer to the EXAMPLES section below.

EXAMPLES
    To delete an interconnect attachment group, run:

        $ gcloud compute interconnects attachments groups delete \
            --project=PROJECT_ID \
            example-attachment-group"

    Although not shown in this example, you can delete multiple interconnect
    attachment groups in a single command.

POSITIONAL ARGUMENTS
     NAME [NAME ...]
        Names of the interconnect attachment groups to delete.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute interconnects attachments groups delete

        $ gcloud beta compute interconnects attachments groups delete
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud compute interconnects attachments groups delete example-attachment-group \
    --project=PROJECT_ID
```

### gcloud compute interconnects attachments groups describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute interconnects attachments groups describe - describe a
        Compute Engine interconnect attachment group

SYNOPSIS
    gcloud compute interconnects attachments groups describe NAME
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute interconnects attachments groups describe is used to
    describe interconnect attachment groups.

    For an example, refer to the EXAMPLES section below.

EXAMPLES
    To describe an interconnect attachment group, run:

        $ gcloud compute interconnects attachments groups describe \
            example-attachment-group \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the interconnect attachment group to describe.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute interconnects attachments groups describe

        $ gcloud beta compute interconnects attachments groups describe
```

### gcloud compute interconnects attachments groups get-operational-status

```text
NAME
    gcloud compute interconnects attachments groups get-operational-status -
        get the operational status of a Compute Engine interconnect attachment
        group

SYNOPSIS
    gcloud compute interconnects attachments groups get-operational-status NAME
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute interconnects attachments groups get-operational-status is
    used to get the operational status of interconnect attachment groups.

    For an example, refer to the EXAMPLES section below.

EXAMPLES
    To get the operational status of interconnect attachment group
    example-attachment-group, run:

        $ gcloud compute interconnects attachments groups \
            get-operational-status example-attachment-group

POSITIONAL ARGUMENTS
     NAME
        Name of the interconnect attachment group to get operational status.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute interconnects attachments groups \
            get-operational-status

        $ gcloud beta compute interconnects attachments groups \
            get-operational-status
```

### gcloud compute interconnects attachments groups list

```text
NAME
    gcloud compute interconnects attachments groups list - list interconnect
        attachment groups

SYNOPSIS
    gcloud compute interconnects attachments groups list [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute interconnects attachments groups list is used to list
    interconnect attachment groups.

    For an example, refer to the EXAMPLES section below.

EXAMPLES
    To list interconnect attachment groups, run:

        $ gcloud compute interconnects attachments groups list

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

        $ gcloud alpha compute interconnects attachments groups list

        $ gcloud beta compute interconnects attachments groups list
```

### gcloud compute interconnects attachments groups remove-members

Adapted (not in the official docs): in this help text, the `remove-members` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute interconnects attachments groups remove-members - remove
        member interconnect attachments from a Compute Engine interconnect
        attachment group

SYNOPSIS
    gcloud compute interconnects attachments groups remove-members NAME
        --attachments=[INTERCONNECT_ATTACHMENT,...] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute interconnects attachments groups remove-members is used to
    remove member interconnect attachments from an interconnect attachment
    group.

    For an example, refer to the EXAMPLES section below.

EXAMPLES
    To remove attachment-1 and attachment-2 from interconnect attachment group
    example-attachment-group, run:

        $ gcloud compute interconnects attachments groups remove-members \
            example-attachment-group \
            --attachments=region-1/attachment-1,region-2/attachment-2 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the interconnect attachment group to update.

REQUIRED FLAGS
     --attachments=[INTERCONNECT_ATTACHMENT,...]
        Member interconnect attachments to add to or remove from the
        interconnect attachment group.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute interconnects attachments groups \
            remove-members

        $ gcloud beta compute interconnects attachments groups remove-members
```

### gcloud compute interconnects attachments groups set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute interconnects attachments groups set-iam-policy - set the
        IAM policy for a Compute Engine interconnect attachment group

SYNOPSIS
    gcloud compute interconnects attachments groups set-iam-policy
        INTERCONNECT_ATTACHMENT_GROUP POLICY_FILE [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Sets the IAM policy for the given interconnect attachment group as defined
    in a JSON or YAML file.

EXAMPLES
    See https://cloud.google.com/iam/docs/managing-policies for details of the
    policy file format and contents.

POSITIONAL ARGUMENTS
     Interconnect attachment group resource - The interconnect attachment group
     to set the IAM policy for. This represents a Cloud resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument interconnect_attachment_group on the command
        line with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INTERCONNECT_ATTACHMENT_GROUP
          ID of the interconnect_attachment_group or fully qualified identifier
          for the interconnect_attachment_group.

          To set the interconnect_attachment_group attribute:
          + provide the argument interconnect_attachment_group on the command
            line.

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
    This command uses the compute/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/compute/

NOTES
    These variants are also available:

        $ gcloud alpha compute interconnects attachments groups \
            set-iam-policy

        $ gcloud beta compute interconnects attachments groups set-iam-policy
```

Adapted (not in the official docs): read-only example in place of the removed `set-iam-policy` example; it shows the current IAM policy of the same resource and changes nothing (see Notes).

```bash
gcloud compute interconnects attachments groups get-iam-policy INTERCONNECT_ATTACHMENT_GROUP_ID \
    --project=PROJECT_ID
```

### gcloud compute interconnects attachments groups test-iam-permissions

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute interconnects attachments groups test-iam-permissions - test
        IAM permissions for a Compute Engine interconnect attachment group

SYNOPSIS
    gcloud compute interconnects attachments groups test-iam-permissions
        INTERCONNECT_ATTACHMENT_GROUP --permissions=[PERMISSIONS,...]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Returns permissions that a caller has on the specified interconnect
    attachment group.

EXAMPLES
    To test if the caller has compute.interconnectAttachmentGroups.get
    permission on an interconnect attachment group, run:

        $ gcloud compute interconnects attachments groups \
            test-iam-permissions my-interconnect-attachment-group \
            --permissions=compute.interconnectAttachmentGroups.get \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Interconnect attachment group resource - The interconnect attachment group
     for which to test permissions. This represents a Cloud resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument interconnect_attachment_group on the command
        line with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INTERCONNECT_ATTACHMENT_GROUP
          ID of the interconnect_attachment_group or fully qualified identifier
          for the interconnect_attachment_group.

          To set the interconnect_attachment_group attribute:
          + provide the argument interconnect_attachment_group on the command
            line.

REQUIRED FLAGS
     --permissions=[PERMISSIONS,...]
        Permissions to be tested.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the compute/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/compute/

NOTES
    These variants are also available:

        $ gcloud alpha compute interconnects attachments groups \
            test-iam-permissions

        $ gcloud beta compute interconnects attachments groups \
            test-iam-permissions
```

### gcloud compute interconnects attachments groups update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute interconnects attachments groups update - update a Compute
        Engine interconnect attachment group

SYNOPSIS
    gcloud compute interconnects attachments groups update NAME
        [--attachments=[INTERCONNECT_ATTACHMENT,...]]
        [--description=DESCRIPTION]
        [--intended-availability-sla=INTENDED_AVAILABILITY_SLA]
        [--update-mask=UPDATE_MASK] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute interconnects attachments groups update is used to update
    interconnect attachment groups.

    For an example, refer to the EXAMPLES section below.

EXAMPLES
    To update an interconnect attachment group example-attachment-group's
    intended availability SLA to PRODUCTION_CRITICAL, run:

        $ gcloud compute interconnects attachments groups update \
            example-attachment-group \
            --intended-availability-sla=PRODUCTION_CRITICAL \
            --project=PROJECT_ID

    To update an interconnect attachment group example-attachment-group's
    description to "example attachment group description", run:

        $ gcloud compute interconnects attachments groups update \
            example-attachment-group \
            --description="example attachment group description" \
            --project=PROJECT_ID

    To update an interconnect attachment group example-attachment-group's
    member attachments to attachment-1 and attachment-2, run:

        $ gcloud compute interconnects attachments groups update \
            example-attachment-group \
            --attachments=region-1/attachment-1,region-2/attachment-2 \
            --update-mask=attachments \
            --project=PROJECT_ID

    Although you can add or remove member attachments using this command, it is
    recommended to add or remove member attachments using the add-members and
    remove-members commands.

POSITIONAL ARGUMENTS
     NAME
        Name of the interconnect attachment group to update.

FLAGS
     --attachments=[INTERCONNECT_ATTACHMENT,...]
        Member interconnect attachments to add to the interconnect attachment
        group initially.

     --description=DESCRIPTION
        An optional, textual description for the interconnect attachment group.

     --intended-availability-sla=INTENDED_AVAILABILITY_SLA
        The availability SLA that the user intends this group to support.

     --update-mask=UPDATE_MASK
        Optional update mask to specify which fields to update. Use commas to
        separate masks. If not specified, all fields present in the command
        will be updated.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute interconnects attachments groups update

        $ gcloud beta compute interconnects attachments groups update
```

### gcloud beta compute interconnects attachments groups add-members

```text
NAME
    gcloud beta compute interconnects attachments groups add-members - add
        member interconnect attachments to a Compute Engine interconnect
        attachment group

SYNOPSIS
    gcloud beta compute interconnects attachments groups add-members NAME
        --attachments=[INTERCONNECT_ATTACHMENT,...] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute interconnects attachments groups create

```text
NAME
    gcloud beta compute interconnects attachments groups create - create a
        Compute Engine interconnect attachment group

SYNOPSIS
    gcloud beta compute interconnects attachments groups create NAME
        --intended-availability-sla=INTENDED_AVAILABILITY_SLA
        [--attachments=[INTERCONNECT_ATTACHMENT,...]]
        [--description=DESCRIPTION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute interconnects attachments groups delete

```text
NAME
    gcloud beta compute interconnects attachments groups delete - delete
        Compute Engine interconnect attachment groups

SYNOPSIS
    gcloud beta compute interconnects attachments groups delete NAME [NAME ...]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute interconnects attachments groups describe

```text
NAME
    gcloud beta compute interconnects attachments groups describe - describe a
        Compute Engine interconnect attachment group

SYNOPSIS
    gcloud beta compute interconnects attachments groups describe NAME
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute interconnects attachments groups get-operational-status

```text
NAME
    gcloud beta compute interconnects attachments groups get-operational-status
        - get the operational status of a Compute Engine interconnect
        attachment group

SYNOPSIS
    gcloud beta compute interconnects attachments groups get-operational-status
        NAME [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute interconnects attachments groups list

```text
NAME
    gcloud beta compute interconnects attachments groups list - list
        interconnect attachment groups

SYNOPSIS
    gcloud beta compute interconnects attachments groups list
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute interconnects attachments groups remove-members

```text
NAME
    gcloud beta compute interconnects attachments groups remove-members -
        remove member interconnect attachments from a Compute Engine
        interconnect attachment group

SYNOPSIS
    gcloud beta compute interconnects attachments groups remove-members NAME
        --attachments=[INTERCONNECT_ATTACHMENT,...] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute interconnects attachments groups set-iam-policy

```text
NAME
    gcloud beta compute interconnects attachments groups set-iam-policy - set
        the IAM policy for a Compute Engine interconnect attachment group

SYNOPSIS
    gcloud beta compute interconnects attachments groups set-iam-policy
        INTERCONNECT_ATTACHMENT_GROUP POLICY_FILE [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute interconnects attachments groups test-iam-permissions

```text
NAME
    gcloud beta compute interconnects attachments groups test-iam-permissions -
        test IAM permissions for a Compute Engine interconnect attachment group

SYNOPSIS
    gcloud beta compute interconnects attachments groups test-iam-permissions
        INTERCONNECT_ATTACHMENT_GROUP --permissions=[PERMISSIONS,...]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute interconnects attachments groups update

```text
NAME
    gcloud beta compute interconnects attachments groups update - update a
        Compute Engine interconnect attachment group

SYNOPSIS
    gcloud beta compute interconnects attachments groups update NAME
        [--attachments=[INTERCONNECT_ATTACHMENT,...]]
        [--description=DESCRIPTION]
        [--intended-availability-sla=INTENDED_AVAILABILITY_SLA]
        [--update-mask=UPDATE_MASK] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute interconnects attachments groups add-members

```text
NAME
    gcloud alpha compute interconnects attachments groups add-members - add
        member interconnect attachments to a Compute Engine interconnect
        attachment group

SYNOPSIS
    gcloud alpha compute interconnects attachments groups add-members NAME
        --attachments=[INTERCONNECT_ATTACHMENT,...] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute interconnects attachments groups create

```text
NAME
    gcloud alpha compute interconnects attachments groups create - create a
        Compute Engine interconnect attachment group

SYNOPSIS
    gcloud alpha compute interconnects attachments groups create NAME
        --intended-availability-sla=INTENDED_AVAILABILITY_SLA
        [--attachments=[INTERCONNECT_ATTACHMENT,...]]
        [--description=DESCRIPTION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute interconnects attachments groups delete

```text
NAME
    gcloud alpha compute interconnects attachments groups delete - delete
        Compute Engine interconnect attachment groups

SYNOPSIS
    gcloud alpha compute interconnects attachments groups delete NAME
        [NAME ...] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute interconnects attachments groups describe

```text
NAME
    gcloud alpha compute interconnects attachments groups describe - describe a
        Compute Engine interconnect attachment group

SYNOPSIS
    gcloud alpha compute interconnects attachments groups describe NAME
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute interconnects attachments groups get-operational-status

```text
NAME
    gcloud alpha compute interconnects attachments groups
        get-operational-status - get the operational status of a Compute Engine
        interconnect attachment group

SYNOPSIS
    gcloud alpha compute interconnects attachments groups
        get-operational-status NAME [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute interconnects attachments groups list

```text
NAME
    gcloud alpha compute interconnects attachments groups list - list
        interconnect attachment groups

SYNOPSIS
    gcloud alpha compute interconnects attachments groups list
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute interconnects attachments groups remove-members

```text
NAME
    gcloud alpha compute interconnects attachments groups remove-members -
        remove member interconnect attachments from a Compute Engine
        interconnect attachment group

SYNOPSIS
    gcloud alpha compute interconnects attachments groups remove-members NAME
        --attachments=[INTERCONNECT_ATTACHMENT,...] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute interconnects attachments groups set-iam-policy

```text
NAME
    gcloud alpha compute interconnects attachments groups set-iam-policy - set
        the IAM policy for a Compute Engine interconnect attachment group

SYNOPSIS
    gcloud alpha compute interconnects attachments groups set-iam-policy
        INTERCONNECT_ATTACHMENT_GROUP POLICY_FILE [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute interconnects attachments groups test-iam-permissions

```text
NAME
    gcloud alpha compute interconnects attachments groups test-iam-permissions
        - test IAM permissions for a Compute Engine interconnect attachment
        group

SYNOPSIS
    gcloud alpha compute interconnects attachments groups test-iam-permissions
        INTERCONNECT_ATTACHMENT_GROUP --permissions=[PERMISSIONS,...]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute interconnects attachments groups update

```text
NAME
    gcloud alpha compute interconnects attachments groups update - update a
        Compute Engine interconnect attachment group

SYNOPSIS
    gcloud alpha compute interconnects attachments groups update NAME
        [--attachments=[INTERCONNECT_ATTACHMENT,...]]
        [--description=DESCRIPTION]
        [--intended-availability-sla=INTENDED_AVAILABILITY_SLA]
        [--update-mask=UPDATE_MASK] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute interconnects attachments groups add-members` | `NAME` | POSITIONAL ARGUMENTS | Name of the interconnect attachment group to update. |
| `gcloud compute interconnects attachments groups add-members` | `--attachments=[INTERCONNECT_ATTACHMENT,...]` | REQUIRED FLAGS | Member interconnect attachments to add to or remove from the interconnect attachment group. |
| `gcloud compute interconnects attachments groups create` | `NAME` | POSITIONAL ARGUMENTS | Name of the interconnect attachment group to create. |
| `gcloud compute interconnects attachments groups create` | `--intended-availability-sla=INTENDED_AVAILABILITY_SLA` | REQUIRED FLAGS | The availability SLA that the user intends this group to support. |
| `gcloud compute interconnects attachments groups create` | `--attachments=[INTERCONNECT_ATTACHMENT,...]` | OPTIONAL FLAGS | Member interconnect attachments to add to the interconnect attachment group initially. |
| `gcloud compute interconnects attachments groups create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | An optional, textual description for the interconnect attachment group. |
| `gcloud compute interconnects attachments groups delete` | `NAME [NAME ...]` | POSITIONAL ARGUMENTS | Names of the interconnect attachment groups to delete. |
| `gcloud compute interconnects attachments groups describe` | `NAME` | POSITIONAL ARGUMENTS | Name of the interconnect attachment group to describe. |
| `gcloud compute interconnects attachments groups get-operational-status` | `NAME` | POSITIONAL ARGUMENTS | Name of the interconnect attachment group to get operational status. |
| `gcloud compute interconnects attachments groups list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute interconnects attachments groups list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compute interconnects attachments groups list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute interconnects attachments groups list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compute interconnects attachments groups list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud compute interconnects attachments groups remove-members` | `NAME` | POSITIONAL ARGUMENTS | Name of the interconnect attachment group to update. |
| `gcloud compute interconnects attachments groups remove-members` | `--attachments=[INTERCONNECT_ATTACHMENT,...]` | REQUIRED FLAGS | Member interconnect attachments to add to or remove from the interconnect attachment group. |
| `gcloud compute interconnects attachments groups set-iam-policy` | `INTERCONNECT_ATTACHMENT_GROUP` | POSITIONAL ARGUMENTS | ID of the interconnect\_attachment\_group or fully qualified identifier for the interconnect\_attachment\_group. |
| `gcloud compute interconnects attachments groups set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |
| `gcloud compute interconnects attachments groups test-iam-permissions` | `INTERCONNECT_ATTACHMENT_GROUP` | POSITIONAL ARGUMENTS | ID of the interconnect\_attachment\_group or fully qualified identifier for the interconnect\_attachment\_group. |
| `gcloud compute interconnects attachments groups test-iam-permissions` | `--permissions=[PERMISSIONS,...]` | REQUIRED FLAGS | Permissions to be tested. |
| `gcloud compute interconnects attachments groups update` | `NAME` | POSITIONAL ARGUMENTS | Name of the interconnect attachment group to update. |
| `gcloud compute interconnects attachments groups update` | `--attachments=[INTERCONNECT_ATTACHMENT,...]` | FLAGS | Member interconnect attachments to add to the interconnect attachment group initially. |
| `gcloud compute interconnects attachments groups update` | `--description=DESCRIPTION` | FLAGS | An optional, textual description for the interconnect attachment group. |
| `gcloud compute interconnects attachments groups update` | `--intended-availability-sla=INTENDED_AVAILABILITY_SLA` | FLAGS | The availability SLA that the user intends this group to support. |
| `gcloud compute interconnects attachments groups update` | `--update-mask=UPDATE_MASK` | FLAGS | Optional update mask to specify which fields to update. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `add-members` / `create` / `delete` / `remove-members` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (IAM policy examples): the `test-iam-permissions` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` / `get-iam-policy` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the example ends with a stray unmatched `"` after `example-attachment-group`; the runnable form drops it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/interconnects/attachments/groups (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
