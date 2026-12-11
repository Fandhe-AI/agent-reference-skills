---
source: https://docs.cloud.google.com/sdk/gcloud/reference/network-services/multicast-group-consumer-activations
---

# gcloud network-services multicast-group-consumer-activations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud network-services multicast-group-consumer-activations create

```text
NAME
    gcloud network-services multicast-group-consumer-activations create -
        create a multicast group consumer activation

SYNOPSIS
    gcloud network-services multicast-group-consumer-activations create
        (MULTICAST_GROUP_CONSUMER_ACTIVATION : --location=LOCATION)
        --multicast-consumer-association=MULTICAST_CONSUMER_ASSOCIATION
        [--async] [--description=DESCRIPTION] [--[no-]enable-logging]
        [--labels=[KEY=VALUE,...]]
        [--multicast-group-range-activation=MULTICAST_GROUP_RANGE_ACTIVATION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a multicast group consumer activation in the specified location of
    the current project.

POSITIONAL ARGUMENTS
     Multicast group consumer activation resource - Name of the multicast group
     consumer activation to be created. The arguments in this group can be used
     to specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument multicast_group_consumer_activation on the
        command line with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MULTICAST_GROUP_CONSUMER_ACTIVATION
          ID of the multicast group consumer activation or fully qualified
          identifier for the multicast group consumer activation.

          To set the multicast_group_consumer_activation attribute:
          + provide the argument multicast_group_consumer_activation on the
            command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument multicast_group_consumer_activation on the
            command line with a fully specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     --multicast-consumer-association=MULTICAST_CONSUMER_ASSOCIATION
        The multicast consumer association to be used.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        The description for the multicast group consumer activation.

     --[no-]enable-logging
        Whether to enable logging for this multicast group consumer activation.
        Use --enable-logging to enable and --no-enable-logging to disable.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --multicast-group-range-activation=MULTICAST_GROUP_RANGE_ACTIVATION
        The multicast group range activation to be used.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the networkservices/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/networking

NOTES
    These variants are also available:

        $ gcloud alpha network-services \
            multicast-group-consumer-activations create

        $ gcloud beta network-services \
            multicast-group-consumer-activations create
```

### gcloud network-services multicast-group-consumer-activations delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`MULTICAST_GROUP_CONSUMER_ACTIVATION_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-services multicast-group-consumer-activations delete -
        delete a multicast group consumer activation

SYNOPSIS
    gcloud network-services multicast-group-consumer-activations delete
        (MULTICAST_GROUP_CONSUMER_ACTIVATION : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a multicast group consumer activation in the specified location of
    the current project.

EXAMPLES
    To delete a multicast group consumer activation in the current project,
    run:

        $ gcloud network-services multicast-group-consumer-activations \
            delete MULTICAST_GROUP_CONSUMER_ACTIVATION_ID --location=zone \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Multicast group consumer activation resource - The multicast group
     consumer activation to delete. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument multicast_group_consumer_activation on the
        command line with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MULTICAST_GROUP_CONSUMER_ACTIVATION
          ID of the multicast group consumer activation or fully qualified
          identifier for the multicast group consumer activation.

          To set the multicast_group_consumer_activation attribute:
          + provide the argument multicast_group_consumer_activation on the
            command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument multicast_group_consumer_activation on the
            command line with a fully specified name;
          + provide the argument --location on the command line.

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
    This command uses the networkservices/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/networking

NOTES
    These variants are also available:

        $ gcloud alpha network-services \
            multicast-group-consumer-activations delete

        $ gcloud beta network-services \
            multicast-group-consumer-activations delete
```

### gcloud network-services multicast-group-consumer-activations describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`MULTICAST_GROUP_CONSUMER_ACTIVATION_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-services multicast-group-consumer-activations describe -
        describe a multicast group consumer activation

SYNOPSIS
    gcloud network-services multicast-group-consumer-activations describe
        (MULTICAST_GROUP_CONSUMER_ACTIVATION : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Show details of a multicast group consumer activation in the specified
    location of the current project.

EXAMPLES
    To describe details of a multicast group consumer activation in the current
    project and location, run:

        $ gcloud network-services multicast-group-consumer-activations \
            describe MULTICAST_GROUP_CONSUMER_ACTIVATION_ID --location=zone \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Multicast group consumer activation resource - The multicast group
     consumer activation to display. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument multicast_group_consumer_activation on the
        command line with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MULTICAST_GROUP_CONSUMER_ACTIVATION
          ID of the multicast group consumer activation or fully qualified
          identifier for the multicast group consumer activation.

          To set the multicast_group_consumer_activation attribute:
          + provide the argument multicast_group_consumer_activation on the
            command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument multicast_group_consumer_activation on the
            command line with a fully specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the networkservices/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/networking

NOTES
    These variants are also available:

        $ gcloud alpha network-services \
            multicast-group-consumer-activations describe

        $ gcloud beta network-services \
            multicast-group-consumer-activations describe
```

### gcloud network-services multicast-group-consumer-activations list

```text
NAME
    gcloud network-services multicast-group-consumer-activations list - list
        multicast group consumer activations

SYNOPSIS
    gcloud network-services multicast-group-consumer-activations list
        --location=LOCATION [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all multicast group consumer activations in the specified location of
    the current project.

EXAMPLES
    To list multicast group consumer activations in the current project and
    location, run:

        $ gcloud network-services multicast-group-consumer-activations \
            list --location=zone

REQUIRED FLAGS
     Location resource - The location of the multicast consumer associations to
     display. This represents a Cloud resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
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
    This command uses the networkservices/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/networking

NOTES
    These variants are also available:

        $ gcloud alpha network-services \
            multicast-group-consumer-activations list

        $ gcloud beta network-services \
            multicast-group-consumer-activations list
```

### gcloud network-services multicast-group-consumer-activations update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`MULTICAST_GROUP_CONSUMER_ACTIVATION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-services multicast-group-consumer-activations update -
        update a multicast group consumer activation

SYNOPSIS
    gcloud network-services multicast-group-consumer-activations update
        (MULTICAST_GROUP_CONSUMER_ACTIVATION : --location=LOCATION) [--async]
        [--description=DESCRIPTION] [--[no-]enable-logging]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a multicast group consumer activation in the specified location of
    the current project.

EXAMPLES
    Update a multicast group consumer activation with the name
    'MULTICAST_GROUP_CONSUMER_ACTIVATION_ID' and location 'zone'.

        $ gcloud network-services multicast-group-consumer-activations \
            update MULTICAST_GROUP_CONSUMER_ACTIVATION_ID --enable-logging \
            --location=zone \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Multicast group consumer activation resource - Name of the multicast group
     consumer activation to be updated. The arguments in this group can be used
     to specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument multicast_group_consumer_activation on the
        command line with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MULTICAST_GROUP_CONSUMER_ACTIVATION
          ID of the multicast group consumer activation or fully qualified
          identifier for the multicast group consumer activation.

          To set the multicast_group_consumer_activation attribute:
          + provide the argument multicast_group_consumer_activation on the
            command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument multicast_group_consumer_activation on the
            command line with a fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        The description for the multicast group consumer activation.

     --[no-]enable-logging
        Whether to enable logging for this multicast group consumer activation.
        Use --enable-logging to enable and --no-enable-logging to disable.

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

              $ gcloud network-services multicast-group-consumer-activations \
                update --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud network-services multicast-group-consumer-activations \
                update --clear-labels --update-labels foo=bar,baz=qux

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
    This command uses the networkservices/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/networking

NOTES
    These variants are also available:

        $ gcloud alpha network-services \
            multicast-group-consumer-activations update

        $ gcloud beta network-services \
            multicast-group-consumer-activations update
```

### gcloud beta network-services multicast-group-consumer-activations create

```text
NAME
    gcloud beta network-services multicast-group-consumer-activations create -
        create a multicast group consumer activation

SYNOPSIS
    gcloud beta network-services multicast-group-consumer-activations create
        (MULTICAST_GROUP_CONSUMER_ACTIVATION : --location=LOCATION)
        --multicast-consumer-association=MULTICAST_CONSUMER_ASSOCIATION
        [--async] [--description=DESCRIPTION] [--[no-]enable-logging]
        [--labels=[KEY=VALUE,...]]
        [--multicast-group-range-activation=MULTICAST_GROUP_RANGE_ACTIVATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-services multicast-group-consumer-activations delete

```text
NAME
    gcloud beta network-services multicast-group-consumer-activations delete -
        delete a multicast group consumer activation

SYNOPSIS
    gcloud beta network-services multicast-group-consumer-activations delete
        (MULTICAST_GROUP_CONSUMER_ACTIVATION : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-services multicast-group-consumer-activations describe

```text
NAME
    gcloud beta network-services multicast-group-consumer-activations describe
        - describe a multicast group consumer activation

SYNOPSIS
    gcloud beta network-services multicast-group-consumer-activations describe
        (MULTICAST_GROUP_CONSUMER_ACTIVATION : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-services multicast-group-consumer-activations list

```text
NAME
    gcloud beta network-services multicast-group-consumer-activations list -
        list multicast group consumer activations

SYNOPSIS
    gcloud beta network-services multicast-group-consumer-activations list
        --location=LOCATION [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-services multicast-group-consumer-activations update

```text
NAME
    gcloud beta network-services multicast-group-consumer-activations update -
        update a multicast group consumer activation

SYNOPSIS
    gcloud beta network-services multicast-group-consumer-activations update
        (MULTICAST_GROUP_CONSUMER_ACTIVATION : --location=LOCATION) [--async]
        [--description=DESCRIPTION] [--[no-]enable-logging]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-services multicast-group-consumer-activations create

```text
NAME
    gcloud alpha network-services multicast-group-consumer-activations create -
        create a multicast group consumer activation

SYNOPSIS
    gcloud alpha network-services multicast-group-consumer-activations create
        (MULTICAST_GROUP_CONSUMER_ACTIVATION : --location=LOCATION)
        --multicast-consumer-association=MULTICAST_CONSUMER_ASSOCIATION
        [--async] [--description=DESCRIPTION] [--[no-]enable-logging]
        [--labels=[KEY=VALUE,...]]
        [--multicast-group-range-activation=MULTICAST_GROUP_RANGE_ACTIVATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-services multicast-group-consumer-activations delete

```text
NAME
    gcloud alpha network-services multicast-group-consumer-activations delete -
        delete a multicast group consumer activation

SYNOPSIS
    gcloud alpha network-services multicast-group-consumer-activations delete
        (MULTICAST_GROUP_CONSUMER_ACTIVATION : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-services multicast-group-consumer-activations describe

```text
NAME
    gcloud alpha network-services multicast-group-consumer-activations describe
        - describe a multicast group consumer activation

SYNOPSIS
    gcloud alpha network-services multicast-group-consumer-activations describe
        (MULTICAST_GROUP_CONSUMER_ACTIVATION : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-services multicast-group-consumer-activations list

```text
NAME
    gcloud alpha network-services multicast-group-consumer-activations list -
        list multicast group consumer activations

SYNOPSIS
    gcloud alpha network-services multicast-group-consumer-activations list
        --location=LOCATION [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-services multicast-group-consumer-activations update

```text
NAME
    gcloud alpha network-services multicast-group-consumer-activations update -
        update a multicast group consumer activation

SYNOPSIS
    gcloud alpha network-services multicast-group-consumer-activations update
        (MULTICAST_GROUP_CONSUMER_ACTIVATION : --location=LOCATION) [--async]
        [--description=DESCRIPTION] [--[no-]enable-logging]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud network-services multicast-group-consumer-activations create` | `MULTICAST_GROUP_CONSUMER_ACTIVATION` | POSITIONAL ARGUMENTS | ID of the multicast group consumer activation or fully qualified identifier for the multicast group consumer activation. |
| `gcloud network-services multicast-group-consumer-activations create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud network-services multicast-group-consumer-activations create` | `--multicast-consumer-association=MULTICAST_CONSUMER_ASSOCIATION` | REQUIRED FLAGS | The multicast consumer association to be used. |
| `gcloud network-services multicast-group-consumer-activations create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-services multicast-group-consumer-activations create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | The description for the multicast group consumer activation. |
| `gcloud network-services multicast-group-consumer-activations create` | `--[no-]enable-logging` | OPTIONAL FLAGS | Whether to enable logging for this multicast group consumer activation. |
| `gcloud network-services multicast-group-consumer-activations create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud network-services multicast-group-consumer-activations create` | `--multicast-group-range-activation=MULTICAST_GROUP_RANGE_ACTIVATION` | OPTIONAL FLAGS | The multicast group range activation to be used. |
| `gcloud network-services multicast-group-consumer-activations delete` | `MULTICAST_GROUP_CONSUMER_ACTIVATION` | POSITIONAL ARGUMENTS | ID of the multicast group consumer activation or fully qualified identifier for the multicast group consumer activation. |
| `gcloud network-services multicast-group-consumer-activations delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud network-services multicast-group-consumer-activations delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-services multicast-group-consumer-activations describe` | `MULTICAST_GROUP_CONSUMER_ACTIVATION` | POSITIONAL ARGUMENTS | ID of the multicast group consumer activation or fully qualified identifier for the multicast group consumer activation. |
| `gcloud network-services multicast-group-consumer-activations describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud network-services multicast-group-consumer-activations list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud network-services multicast-group-consumer-activations list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud network-services multicast-group-consumer-activations list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud network-services multicast-group-consumer-activations list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud network-services multicast-group-consumer-activations list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud network-services multicast-group-consumer-activations list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud network-services multicast-group-consumer-activations update` | `MULTICAST_GROUP_CONSUMER_ACTIVATION` | POSITIONAL ARGUMENTS | ID of the multicast group consumer activation or fully qualified identifier for the multicast group consumer activation. |
| `gcloud network-services multicast-group-consumer-activations update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud network-services multicast-group-consumer-activations update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-services multicast-group-consumer-activations update` | `--description=DESCRIPTION` | FLAGS | The description for the multicast group consumer activation. |
| `gcloud network-services multicast-group-consumer-activations update` | `--[no-]enable-logging` | FLAGS | Whether to enable logging for this multicast group consumer activation. |
| `gcloud network-services multicast-group-consumer-activations update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud network-services multicast-group-consumer-activations update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud network-services multicast-group-consumer-activations update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`MULTICAST_GROUP_CONSUMER_ACTIVATION_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/network-services/multicast-group-consumer-activations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
