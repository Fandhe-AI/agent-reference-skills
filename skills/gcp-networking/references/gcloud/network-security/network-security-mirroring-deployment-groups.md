---
source: https://docs.cloud.google.com/sdk/gcloud/reference/network-security/mirroring-deployment-groups
---

# gcloud network-security mirroring-deployment-groups

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud network-security mirroring-deployment-groups create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NETWORK_ID`); the example starts on its own line instead of after "run:" (Notes); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-security mirroring-deployment-groups create - create a
        Mirroring Deployment Group

SYNOPSIS
    gcloud network-security mirroring-deployment-groups create
        (MIRRORING_DEPLOYMENT_GROUP : --location=LOCATION) --network=NETWORK
        [--async] [--description=DESCRIPTION] [--labels=[KEY=VALUE,...]]
        [--max-wait=MAX_WAIT; default="20m"] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a mirroring deployment group. Successful creation of a deployment
    group results in a deployment group in ACTIVE state. Check the progress of
    deployment group creation by using gcloud network-security
    mirroring-deployment-groups list.

    For more examples, refer to the EXAMPLES section below.

EXAMPLES
    To create a mirroring deployment group called my-deployment-group, in
    project ID my-project, run:

        $ gcloud network-security mirroring-deployment-groups create \
            my-deployment-group --project=PROJECT_ID --location=global \
            --network=NETWORK_ID

    OR

        $ gcloud network-security mirroring-deployment-groups create \
            my-deployment-group --project=PROJECT_ID --location=global \
            --network=projects/PROJECT_ID/global/networks/NETWORK_ID

    OR

        $ gcloud network-security mirroring-deployment-groups create \
            projects/PROJECT_ID/locations/global/mirroringDeploymentGroups/my-deployment-group \
            --network=projects/PROJECT_ID/global/networks/NETWORK_ID

    OR

        $ gcloud network-security mirroring-deployment-groups create \
            projects/PROJECT_ID/locations/global/mirroringDeploymentGroups/my-deployment-group \
            --network=projects/PROJECT_ID/global/networks/NETWORK_ID \
            --description="my-description"

POSITIONAL ARGUMENTS
     Mirroring deployment group resource - Mirroring Deployment Group. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument MIRRORING_DEPLOYMENT_GROUP on the command line
        with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MIRRORING_DEPLOYMENT_GROUP
          ID of the mirroring deployment group or fully qualified identifier
          for the mirroring deployment group.

          To set the deployment-group-id attribute:
          + provide the argument MIRRORING_DEPLOYMENT_GROUP on the command
            line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the mirroring deployment group.

          To set the location attribute:
          + provide the argument MIRRORING_DEPLOYMENT_GROUP on the command
            line with a fully specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     Network resource - Mirroring Deployment Group. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --network on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --network=NETWORK
          ID of the network or fully qualified identifier for the network.

          To set the network-name attribute:
          + provide the argument --network on the command line.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is True. Enabled by default, use --no-async to
        disable.

     --description=DESCRIPTION
        Description of the mirroring deployment group

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --max-wait=MAX_WAIT; default="20m"
        Time to synchronously wait for the operation to complete, after which
        the operation continues asynchronously. Ignored if --no-async isn't
        specified. See $ gcloud topic datetimes for information on time
        formats.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha network-security mirroring-deployment-groups create

        $ gcloud beta network-security mirroring-deployment-groups create
```

### gcloud network-security mirroring-deployment-groups delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`MIRRORING_DEPLOYMENT_GROUP_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-security mirroring-deployment-groups delete - delete a
        Mirroring Deployment Group

SYNOPSIS
    gcloud network-security mirroring-deployment-groups delete
        (MIRRORING_DEPLOYMENT_GROUP : --location=LOCATION) [--async]
        [--max-wait=MAX_WAIT; default="20m"] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a mirroring deployment group. Check the progress of deployment group
    deletion by using gcloud network-security mirroring-deployment-groups list.

    For more examples, refer to the EXAMPLES section below.

EXAMPLES
    To delete a mirroring deployment group called MIRRORING_DEPLOYMENT_GROUP_ID, in
    project ID PROJECT_ID, run:

        $ gcloud network-security mirroring-deployment-groups delete \
            MIRRORING_DEPLOYMENT_GROUP_ID --project=PROJECT_ID --location=global

    OR

        $ gcloud network-security mirroring-deployment-groups delete \
            projects/PROJECT_ID/locations/global/mirroringDeploymentGroups/MIRRORING_DEPLOYMENT_GROUP_ID

POSITIONAL ARGUMENTS
     Mirroring deployment group resource - Mirroring Deployment Group. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument MIRRORING_DEPLOYMENT_GROUP on the command line
        with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MIRRORING_DEPLOYMENT_GROUP
          ID of the mirroring deployment group or fully qualified identifier
          for the mirroring deployment group.

          To set the deployment-group-id attribute:
          + provide the argument MIRRORING_DEPLOYMENT_GROUP on the command
            line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the mirroring deployment group.

          To set the location attribute:
          + provide the argument MIRRORING_DEPLOYMENT_GROUP on the command
            line with a fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is True. Enabled by default, use --no-async to
        disable.

     --max-wait=MAX_WAIT; default="20m"
        Time to synchronously wait for the operation to complete, after which
        the operation continues asynchronously. Ignored if --no-async isn't
        specified. See $ gcloud topic datetimes for information on time
        formats.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha network-security mirroring-deployment-groups delete

        $ gcloud beta network-security mirroring-deployment-groups delete
```

### gcloud network-security mirroring-deployment-groups describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`MIRRORING_DEPLOYMENT_GROUP_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-security mirroring-deployment-groups describe - describe a
        Mirroring Deployment Group

SYNOPSIS
    gcloud network-security mirroring-deployment-groups describe
        (MIRRORING_DEPLOYMENT_GROUP : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a mirroring deployment group.

    For more examples, refer to the EXAMPLES section below.

EXAMPLES
    To get a description of a mirroring deployment group called
    MIRRORING_DEPLOYMENT_GROUP_ID in project ID PROJECT_ID, run:

        $ gcloud network-security mirroring-deployment-groups describe \
            MIRRORING_DEPLOYMENT_GROUP_ID --project=PROJECT_ID --location=global

    OR

        $ gcloud network-security mirroring-deployment-groups describe \
            projects/PROJECT_ID/locations/global/mirroringDeploymentGroups/MIRRORING_DEPLOYMENT_GROUP_ID

POSITIONAL ARGUMENTS
     Mirroring deployment group resource - Mirroring Deployment Group. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument MIRRORING_DEPLOYMENT_GROUP on the command line
        with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MIRRORING_DEPLOYMENT_GROUP
          ID of the mirroring deployment group or fully qualified identifier
          for the mirroring deployment group.

          To set the deployment-group-id attribute:
          + provide the argument MIRRORING_DEPLOYMENT_GROUP on the command
            line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the mirroring deployment group.

          To set the location attribute:
          + provide the argument MIRRORING_DEPLOYMENT_GROUP on the command
            line with a fully specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha network-security mirroring-deployment-groups describe

        $ gcloud beta network-security mirroring-deployment-groups describe
```

### gcloud network-security mirroring-deployment-groups list

```text
NAME
    gcloud network-security mirroring-deployment-groups list - list Mirroring
        Deployment Groups

SYNOPSIS
    gcloud network-security mirroring-deployment-groups list
        [--location=LOCATION] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List mirroring deployment groups.

    For more examples, refer to the EXAMPLES section below.

EXAMPLES
    To list mirroring deployment groups in project ID my-project, run:

        $ gcloud network-security mirroring-deployment-groups list \
            --location=global --project=my-project

    OR

        $ gcloud network-security mirroring-deployment-groups list \
            --location=global

FLAGS
     Location resource - The location for a list operation This represents a
     Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * Location of the Mirroring Deployment Group. Defaults to global with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line;
        * Location of the Mirroring Deployment Group. Defaults to global.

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

        $ gcloud alpha network-security mirroring-deployment-groups list

        $ gcloud beta network-security mirroring-deployment-groups list
```

### gcloud network-security mirroring-deployment-groups update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`MIRRORING_DEPLOYMENT_GROUP_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-security mirroring-deployment-groups update - update a
        Mirroring Deployment Group

SYNOPSIS
    gcloud network-security mirroring-deployment-groups update
        (MIRRORING_DEPLOYMENT_GROUP : --location=LOCATION) [--async]
        [--description=DESCRIPTION] [--max-wait=MAX_WAIT; default="20m"]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a mirroring deployment group. Check the progress of deployment group
    update by using gcloud network-security mirroring-deployment-groups list.

    For examples refer to the EXAMPLES section below.

EXAMPLES
    To update labels k1 and k2, run:

        $ gcloud network-security mirroring-deployment-groups update \
            MIRRORING_DEPLOYMENT_GROUP_ID --project=PROJECT_ID --location=global \
            --update-labels=k1=v1,k2=v2

    To remove labels k3 and k4, run:

        $ gcloud network-security mirroring-deployment-groups update \
            MIRRORING_DEPLOYMENT_GROUP_ID --project=PROJECT_ID --location=global \
            --remove-labels=k3,k4

    To clear all labels from the mirroring deployment group, run:

        $ gcloud network-security mirroring-deployment-groups update \
            MIRRORING_DEPLOYMENT_GROUP_ID --project=PROJECT_ID --location=global \
            --clear-labels

    To update description to 'new description', run:

        $ gcloud network-security mirroring-deployment-groups update \
            MIRRORING_DEPLOYMENT_GROUP_ID --project=PROJECT_ID --location=global \
            --description="new description"

POSITIONAL ARGUMENTS
     Mirroring deployment group resource - Mirroring Deployment Group. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument MIRRORING_DEPLOYMENT_GROUP on the command line
        with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MIRRORING_DEPLOYMENT_GROUP
          ID of the mirroring deployment group or fully qualified identifier
          for the mirroring deployment group.

          To set the deployment-group-id attribute:
          + provide the argument MIRRORING_DEPLOYMENT_GROUP on the command
            line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the mirroring deployment group.

          To set the location attribute:
          + provide the argument MIRRORING_DEPLOYMENT_GROUP on the command
            line with a fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is True. Enabled by default, use --no-async to
        disable.

     --description=DESCRIPTION
        Description of the mirroring deployment group

     --max-wait=MAX_WAIT; default="20m"
        Time to synchronously wait for the operation to complete, after which
        the operation continues asynchronously. Ignored if --no-async isn't
        specified. See $ gcloud topic datetimes for information on time
        formats.

     --update-labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to update. If a label exists, its value
        is modified. Otherwise, a new label is created.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     At most one of these can be specified:

       --clear-labels
          Remove all labels. If --update-labels is also specified then
          --clear-labels is applied first.

          For example, to remove all labels:

              $ gcloud network-security mirroring-deployment-groups update \
                --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud network-security mirroring-deployment-groups update \
                --clear-labels --update-labels foo=bar,baz=qux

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

NOTES
    These variants are also available:

        $ gcloud alpha network-security mirroring-deployment-groups update

        $ gcloud beta network-security mirroring-deployment-groups update
```

### gcloud beta network-security mirroring-deployment-groups create

```text
NAME
    gcloud beta network-security mirroring-deployment-groups create - create a
        Mirroring Deployment Group

SYNOPSIS
    gcloud beta network-security mirroring-deployment-groups create
        (MIRRORING_DEPLOYMENT_GROUP : --location=LOCATION) --network=NETWORK
        [--async] [--description=DESCRIPTION] [--labels=[KEY=VALUE,...]]
        [--max-wait=MAX_WAIT; default="20m"] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-security mirroring-deployment-groups delete

```text
NAME
    gcloud beta network-security mirroring-deployment-groups delete - delete a
        Mirroring Deployment Group

SYNOPSIS
    gcloud beta network-security mirroring-deployment-groups delete
        (MIRRORING_DEPLOYMENT_GROUP : --location=LOCATION) [--async]
        [--max-wait=MAX_WAIT; default="20m"] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-security mirroring-deployment-groups describe

```text
NAME
    gcloud beta network-security mirroring-deployment-groups describe -
        describe a Mirroring Deployment Group

SYNOPSIS
    gcloud beta network-security mirroring-deployment-groups describe
        (MIRRORING_DEPLOYMENT_GROUP : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-security mirroring-deployment-groups list

```text
NAME
    gcloud beta network-security mirroring-deployment-groups list - list
        Mirroring Deployment Groups

SYNOPSIS
    gcloud beta network-security mirroring-deployment-groups list
        [--location=LOCATION] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-security mirroring-deployment-groups update

```text
NAME
    gcloud beta network-security mirroring-deployment-groups update - update a
        Mirroring Deployment Group

SYNOPSIS
    gcloud beta network-security mirroring-deployment-groups update
        (MIRRORING_DEPLOYMENT_GROUP : --location=LOCATION) [--async]
        [--description=DESCRIPTION] [--max-wait=MAX_WAIT; default="20m"]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-security mirroring-deployment-groups create

```text
NAME
    gcloud alpha network-security mirroring-deployment-groups create - create a
        Mirroring Deployment Group

SYNOPSIS
    gcloud alpha network-security mirroring-deployment-groups create
        (MIRRORING_DEPLOYMENT_GROUP : --location=LOCATION) --network=NETWORK
        [--async] [--description=DESCRIPTION] [--labels=[KEY=VALUE,...]]
        [--max-wait=MAX_WAIT; default="20m"] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-security mirroring-deployment-groups delete

```text
NAME
    gcloud alpha network-security mirroring-deployment-groups delete - delete a
        Mirroring Deployment Group

SYNOPSIS
    gcloud alpha network-security mirroring-deployment-groups delete
        (MIRRORING_DEPLOYMENT_GROUP : --location=LOCATION) [--async]
        [--max-wait=MAX_WAIT; default="20m"] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-security mirroring-deployment-groups describe

```text
NAME
    gcloud alpha network-security mirroring-deployment-groups describe -
        describe a Mirroring Deployment Group

SYNOPSIS
    gcloud alpha network-security mirroring-deployment-groups describe
        (MIRRORING_DEPLOYMENT_GROUP : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-security mirroring-deployment-groups list

```text
NAME
    gcloud alpha network-security mirroring-deployment-groups list - list
        Mirroring Deployment Groups

SYNOPSIS
    gcloud alpha network-security mirroring-deployment-groups list
        [--location=LOCATION] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-security mirroring-deployment-groups update

```text
NAME
    gcloud alpha network-security mirroring-deployment-groups update - update a
        Mirroring Deployment Group

SYNOPSIS
    gcloud alpha network-security mirroring-deployment-groups update
        (MIRRORING_DEPLOYMENT_GROUP : --location=LOCATION) [--async]
        [--description=DESCRIPTION] [--max-wait=MAX_WAIT; default="20m"]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud network-security mirroring-deployment-groups create` | `MIRRORING_DEPLOYMENT_GROUP` | POSITIONAL ARGUMENTS | ID of the mirroring deployment group or fully qualified identifier for the mirroring deployment group. |
| `gcloud network-security mirroring-deployment-groups create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the mirroring deployment group. |
| `gcloud network-security mirroring-deployment-groups create` | `--network=NETWORK` | REQUIRED FLAGS | ID of the network or fully qualified identifier for the network. |
| `gcloud network-security mirroring-deployment-groups create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-security mirroring-deployment-groups create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Description of the mirroring deployment group |
| `gcloud network-security mirroring-deployment-groups create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud network-security mirroring-deployment-groups create` | `--max-wait=MAX_WAIT` | OPTIONAL FLAGS | Time to synchronously wait for the operation to complete, after which the operation continues asynchronously. Default: "20m". |
| `gcloud network-security mirroring-deployment-groups delete` | `MIRRORING_DEPLOYMENT_GROUP` | POSITIONAL ARGUMENTS | ID of the mirroring deployment group or fully qualified identifier for the mirroring deployment group. |
| `gcloud network-security mirroring-deployment-groups delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the mirroring deployment group. |
| `gcloud network-security mirroring-deployment-groups delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-security mirroring-deployment-groups delete` | `--max-wait=MAX_WAIT` | FLAGS | Time to synchronously wait for the operation to complete, after which the operation continues asynchronously. Default: "20m". |
| `gcloud network-security mirroring-deployment-groups describe` | `MIRRORING_DEPLOYMENT_GROUP` | POSITIONAL ARGUMENTS | ID of the mirroring deployment group or fully qualified identifier for the mirroring deployment group. |
| `gcloud network-security mirroring-deployment-groups describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the mirroring deployment group. |
| `gcloud network-security mirroring-deployment-groups list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud network-security mirroring-deployment-groups list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud network-security mirroring-deployment-groups list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud network-security mirroring-deployment-groups list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud network-security mirroring-deployment-groups list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud network-security mirroring-deployment-groups list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud network-security mirroring-deployment-groups update` | `MIRRORING_DEPLOYMENT_GROUP` | POSITIONAL ARGUMENTS | ID of the mirroring deployment group or fully qualified identifier for the mirroring deployment group. |
| `gcloud network-security mirroring-deployment-groups update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the mirroring deployment group. |
| `gcloud network-security mirroring-deployment-groups update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-security mirroring-deployment-groups update` | `--description=DESCRIPTION` | FLAGS | Description of the mirroring deployment group |
| `gcloud network-security mirroring-deployment-groups update` | `--max-wait=MAX_WAIT` | FLAGS | Time to synchronously wait for the operation to complete, after which the operation continues asynchronously. Default: "20m". |
| `gcloud network-security mirroring-deployment-groups update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud network-security mirroring-deployment-groups update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud network-security mirroring-deployment-groups update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`MIRRORING_DEPLOYMENT_GROUP_ID`, `NETWORK_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: the help puts the `gcloud network-security mirroring-deployment-groups create` example on the same line as the sentence before it ("... run:        $ gcloud network-security mirroring-deployment-groups create ..."); this page starts the example on its own line, so that it is shown and adapted as the other examples are (Adapted).
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/network-security/mirroring-deployment-groups (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
