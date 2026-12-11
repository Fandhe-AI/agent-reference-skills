---
source: https://docs.cloud.google.com/sdk/gcloud/reference/network-services/multicast-group-ranges
---

# gcloud network-services multicast-group-ranges

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud network-services multicast-group-ranges create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-services multicast-group-ranges create - create a multicast
        group range

SYNOPSIS
    gcloud network-services multicast-group-ranges create
        (MULTICAST_GROUP_RANGE : --location=LOCATION)
        --multicast-domain=MULTICAST_DOMAIN
        --reserved-internal-range=RESERVED_INTERNAL_RANGE [--async]
        [--consumer-accept-list=[CONSUMER_ACCEPT_LIST,...]]
        [--description=DESCRIPTION] [--distribution-scope=DISTRIBUTION_SCOPE]
        [--[no-]enable-logging] [--labels=[KEY=VALUE,...]]
        [--require-explicit-accept] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a multicast group range in the specified location of the current
    project.

EXAMPLES
    Create a multicast group range with the name 'my-multicast-group-range',
    reserved-internal-range 'path-to-ir', multicast-domain 'path-to-md', and
    location 'global'.

        $ gcloud network-services multicast-group-ranges create \
            my-multicast-group-range --reserved-internal-range=path-to-ir \
            --multicast-domain=path-to-md --location=global \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Multicast group range resource - Name of the multicast group range to be
     created. The arguments in this group can be used to specify the attributes
     of this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument multicast_group_range on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MULTICAST_GROUP_RANGE
          ID of the multicast group range or fully qualified identifier for the
          multicast group range.

          To set the multicast_group_range attribute:
          + provide the argument multicast_group_range on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument multicast_group_range on the command line
            with a fully specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     --multicast-domain=MULTICAST_DOMAIN
        The multicast domain to be used.

     --reserved-internal-range=RESERVED_INTERNAL_RANGE
        The reserved internal range to be used.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --consumer-accept-list=[CONSUMER_ACCEPT_LIST,...]
        An optional list of consumer projects that can use this multicast group
        range.

     --description=DESCRIPTION
        The description for the multicast group range.

     --distribution-scope=DISTRIBUTION_SCOPE
        Distribution scope of this multicast group range. DISTRIBUTION_SCOPE
        must be one of: distribution-scope-unspecified, intra-region,
        intra-zone.

     --[no-]enable-logging
        Whether to enable logging for this multicast group range. Use
        --enable-logging to enable and --no-enable-logging to disable.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --require-explicit-accept
        Whether an empty consumer accept list will reject all consumer
        projects.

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

        $ gcloud alpha network-services multicast-group-ranges create

        $ gcloud beta network-services multicast-group-ranges create
```

### gcloud network-services multicast-group-ranges delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`MULTICAST_GROUP_RANGE_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-services multicast-group-ranges delete - delete a multicast
        group range

SYNOPSIS
    gcloud network-services multicast-group-ranges delete
        (MULTICAST_GROUP_RANGE : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a multicast group range in the specified location of the current
    project.

EXAMPLES
    To delete a multicast group range in the current project, run:

        $ gcloud network-services multicast-group-ranges delete \
            MULTICAST_GROUP_RANGE_ID --location=global \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Multicast group range resource - The multicast group range to delete. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument multicast_group_range on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MULTICAST_GROUP_RANGE
          ID of the multicast group range or fully qualified identifier for the
          multicast group range.

          To set the multicast_group_range attribute:
          + provide the argument multicast_group_range on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument multicast_group_range on the command line
            with a fully specified name;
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

        $ gcloud alpha network-services multicast-group-ranges delete

        $ gcloud beta network-services multicast-group-ranges delete
```

### gcloud network-services multicast-group-ranges describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`MULTICAST_GROUP_RANGE_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-services multicast-group-ranges describe - describe a
        multicast group range

SYNOPSIS
    gcloud network-services multicast-group-ranges describe
        (MULTICAST_GROUP_RANGE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Show details of a multicast group range in the specified location of the
    current project.

EXAMPLES
    To describe a multicast group range in the current project, run:

        $ gcloud network-services multicast-group-ranges describe \
            MULTICAST_GROUP_RANGE_ID --location=global \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Multicast group range resource - The multicast group range to display. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument multicast_group_range on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MULTICAST_GROUP_RANGE
          ID of the multicast group range or fully qualified identifier for the
          multicast group range.

          To set the multicast_group_range attribute:
          + provide the argument multicast_group_range on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument multicast_group_range on the command line
            with a fully specified name;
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

        $ gcloud alpha network-services multicast-group-ranges describe

        $ gcloud beta network-services multicast-group-ranges describe
```

### gcloud network-services multicast-group-ranges list

```text
NAME
    gcloud network-services multicast-group-ranges list - list multicast group
        ranges

SYNOPSIS
    gcloud network-services multicast-group-ranges list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all multicast group ranges in the specified location of the current
    project.

EXAMPLES
    To list multicast group ranges in the current project, run:

        $ gcloud network-services multicast-group-ranges list \
            --location=global

REQUIRED FLAGS
     Location resource - The location of the multicast group ranges to display.
     This represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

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

        $ gcloud alpha network-services multicast-group-ranges list

        $ gcloud beta network-services multicast-group-ranges list
```

### gcloud network-services multicast-group-ranges update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`MULTICAST_GROUP_RANGE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-services multicast-group-ranges update - update a multicast
        group range

SYNOPSIS
    gcloud network-services multicast-group-ranges update
        (MULTICAST_GROUP_RANGE : --location=LOCATION) [--async]
        [--description=DESCRIPTION] [--[no-]enable-logging]
        [--[no-]require-explicit-accept] [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--consumer-accept-list=[CONSUMER_ACCEPT_LIST,...]
          | --add-consumer-accept-list=[ADD_CONSUMER_ACCEPT_LIST,...]
          --clear-consumer-accept-list
          | --remove-consumer-accept-list=[REMOVE_CONSUMER_ACCEPT_LIST,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a multicast group range in the specified location of the current
    project.

EXAMPLES
    Update a multicast group range with the name 'MULTICAST_GROUP_RANGE_ID' and
    location 'global'.

        $ gcloud network-services multicast-group-ranges update \
            MULTICAST_GROUP_RANGE_ID --require-explicit-accept \
            --enable-logging --location=global \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Multicast group range resource - Name of the multicast group range to be
     updated. The arguments in this group can be used to specify the attributes
     of this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument multicast_group_range on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MULTICAST_GROUP_RANGE
          ID of the multicast group range or fully qualified identifier for the
          multicast group range.

          To set the multicast_group_range attribute:
          + provide the argument multicast_group_range on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument multicast_group_range on the command line
            with a fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        The description for the multicast group range.

     --[no-]enable-logging
        Whether to enable logging for this multicast group range. Use
        --enable-logging to enable and --no-enable-logging to disable.

     --[no-]require-explicit-accept
        Whether an empty consumer accept list will reject all consumer
        projects. Use --require-explicit-accept to enable and
        --no-require-explicit-accept to disable.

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

              $ gcloud network-services multicast-group-ranges update \
                --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud network-services multicast-group-ranges update \
                --clear-labels --update-labels foo=bar,baz=qux

       --remove-labels=[KEY,...]
          List of label keys to remove. If a label does not exist it is
          silently ignored. If --update-labels is also specified then
          --update-labels is applied first.

     Update consumer_accept_list.

     At most one of these can be specified:

       --consumer-accept-list=[CONSUMER_ACCEPT_LIST,...]
          Set consumer_accept_list to new value.

       Or at least one of these can be specified:

         --add-consumer-accept-list=[ADD_CONSUMER_ACCEPT_LIST,...]
            Add new value to consumer_accept_list list.

         At most one of these can be specified:

           --clear-consumer-accept-list
              Clear consumer_accept_list value and set to empty list.

           --remove-consumer-accept-list=[REMOVE_CONSUMER_ACCEPT_LIST,...]
              Remove existing value from consumer_accept_list list.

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

        $ gcloud alpha network-services multicast-group-ranges update

        $ gcloud beta network-services multicast-group-ranges update
```

### gcloud beta network-services multicast-group-ranges create

```text
NAME
    gcloud beta network-services multicast-group-ranges create - create a
        multicast group range

SYNOPSIS
    gcloud beta network-services multicast-group-ranges create
        (MULTICAST_GROUP_RANGE : --location=LOCATION)
        --multicast-domain=MULTICAST_DOMAIN
        --reserved-internal-range=RESERVED_INTERNAL_RANGE [--async]
        [--consumer-accept-list=[CONSUMER_ACCEPT_LIST,...]]
        [--description=DESCRIPTION] [--distribution-scope=DISTRIBUTION_SCOPE]
        [--[no-]enable-logging] [--labels=[KEY=VALUE,...]]
        [--require-explicit-accept] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-services multicast-group-ranges delete

```text
NAME
    gcloud beta network-services multicast-group-ranges delete - delete a
        multicast group range

SYNOPSIS
    gcloud beta network-services multicast-group-ranges delete
        (MULTICAST_GROUP_RANGE : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-services multicast-group-ranges describe

```text
NAME
    gcloud beta network-services multicast-group-ranges describe - describe a
        multicast group range

SYNOPSIS
    gcloud beta network-services multicast-group-ranges describe
        (MULTICAST_GROUP_RANGE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-services multicast-group-ranges list

```text
NAME
    gcloud beta network-services multicast-group-ranges list - list multicast
        group ranges

SYNOPSIS
    gcloud beta network-services multicast-group-ranges list
        --location=LOCATION [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-services multicast-group-ranges update

```text
NAME
    gcloud beta network-services multicast-group-ranges update - update a
        multicast group range

SYNOPSIS
    gcloud beta network-services multicast-group-ranges update
        (MULTICAST_GROUP_RANGE : --location=LOCATION) [--async]
        [--description=DESCRIPTION] [--[no-]enable-logging]
        [--[no-]require-explicit-accept] [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--consumer-accept-list=[CONSUMER_ACCEPT_LIST,...]
          | --add-consumer-accept-list=[ADD_CONSUMER_ACCEPT_LIST,...]
          --clear-consumer-accept-list
          | --remove-consumer-accept-list=[REMOVE_CONSUMER_ACCEPT_LIST,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-services multicast-group-ranges create

```text
NAME
    gcloud alpha network-services multicast-group-ranges create - create a
        multicast group range

SYNOPSIS
    gcloud alpha network-services multicast-group-ranges create
        (MULTICAST_GROUP_RANGE : --location=LOCATION)
        --multicast-domain=MULTICAST_DOMAIN
        --reserved-internal-range=RESERVED_INTERNAL_RANGE [--async]
        [--consumer-accept-list=[CONSUMER_ACCEPT_LIST,...]]
        [--description=DESCRIPTION] [--distribution-scope=DISTRIBUTION_SCOPE]
        [--[no-]enable-logging] [--labels=[KEY=VALUE,...]]
        [--require-explicit-accept] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-services multicast-group-ranges delete

```text
NAME
    gcloud alpha network-services multicast-group-ranges delete - delete a
        multicast group range

SYNOPSIS
    gcloud alpha network-services multicast-group-ranges delete
        (MULTICAST_GROUP_RANGE : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-services multicast-group-ranges describe

```text
NAME
    gcloud alpha network-services multicast-group-ranges describe - describe a
        multicast group range

SYNOPSIS
    gcloud alpha network-services multicast-group-ranges describe
        (MULTICAST_GROUP_RANGE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-services multicast-group-ranges list

```text
NAME
    gcloud alpha network-services multicast-group-ranges list - list multicast
        group ranges

SYNOPSIS
    gcloud alpha network-services multicast-group-ranges list
        --location=LOCATION [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-services multicast-group-ranges update

```text
NAME
    gcloud alpha network-services multicast-group-ranges update - update a
        multicast group range

SYNOPSIS
    gcloud alpha network-services multicast-group-ranges update
        (MULTICAST_GROUP_RANGE : --location=LOCATION) [--async]
        [--description=DESCRIPTION] [--[no-]enable-logging]
        [--[no-]require-explicit-accept] [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--consumer-accept-list=[CONSUMER_ACCEPT_LIST,...]
          | --add-consumer-accept-list=[ADD_CONSUMER_ACCEPT_LIST,...]
          --clear-consumer-accept-list
          | --remove-consumer-accept-list=[REMOVE_CONSUMER_ACCEPT_LIST,...]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud network-services multicast-group-ranges create` | `MULTICAST_GROUP_RANGE` | POSITIONAL ARGUMENTS | ID of the multicast group range or fully qualified identifier for the multicast group range. |
| `gcloud network-services multicast-group-ranges create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud network-services multicast-group-ranges create` | `--multicast-domain=MULTICAST_DOMAIN` | REQUIRED FLAGS | The multicast domain to be used. |
| `gcloud network-services multicast-group-ranges create` | `--reserved-internal-range=RESERVED_INTERNAL_RANGE` | REQUIRED FLAGS | The reserved internal range to be used. |
| `gcloud network-services multicast-group-ranges create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-services multicast-group-ranges create` | `--consumer-accept-list=[CONSUMER_ACCEPT_LIST,...]` | OPTIONAL FLAGS | An optional list of consumer projects that can use this multicast group range. |
| `gcloud network-services multicast-group-ranges create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | The description for the multicast group range. |
| `gcloud network-services multicast-group-ranges create` | `--distribution-scope=DISTRIBUTION_SCOPE` | OPTIONAL FLAGS | Distribution scope of this multicast group range. |
| `gcloud network-services multicast-group-ranges create` | `--[no-]enable-logging` | OPTIONAL FLAGS | Whether to enable logging for this multicast group range. |
| `gcloud network-services multicast-group-ranges create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud network-services multicast-group-ranges create` | `--require-explicit-accept` | OPTIONAL FLAGS | Whether an empty consumer accept list will reject all consumer projects. |
| `gcloud network-services multicast-group-ranges delete` | `MULTICAST_GROUP_RANGE` | POSITIONAL ARGUMENTS | ID of the multicast group range or fully qualified identifier for the multicast group range. |
| `gcloud network-services multicast-group-ranges delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud network-services multicast-group-ranges delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-services multicast-group-ranges describe` | `MULTICAST_GROUP_RANGE` | POSITIONAL ARGUMENTS | ID of the multicast group range or fully qualified identifier for the multicast group range. |
| `gcloud network-services multicast-group-ranges describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud network-services multicast-group-ranges list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud network-services multicast-group-ranges list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud network-services multicast-group-ranges list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud network-services multicast-group-ranges list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud network-services multicast-group-ranges list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud network-services multicast-group-ranges list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud network-services multicast-group-ranges update` | `MULTICAST_GROUP_RANGE` | POSITIONAL ARGUMENTS | ID of the multicast group range or fully qualified identifier for the multicast group range. |
| `gcloud network-services multicast-group-ranges update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud network-services multicast-group-ranges update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-services multicast-group-ranges update` | `--description=DESCRIPTION` | FLAGS | The description for the multicast group range. |
| `gcloud network-services multicast-group-ranges update` | `--[no-]enable-logging` | FLAGS | Whether to enable logging for this multicast group range. |
| `gcloud network-services multicast-group-ranges update` | `--[no-]require-explicit-accept` | FLAGS | Whether an empty consumer accept list will reject all consumer projects. |
| `gcloud network-services multicast-group-ranges update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud network-services multicast-group-ranges update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud network-services multicast-group-ranges update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |
| `gcloud network-services multicast-group-ranges update` | `--consumer-accept-list=[CONSUMER_ACCEPT_LIST,...]` | FLAGS | Set consumer\_accept\_list to new value. |
| `gcloud network-services multicast-group-ranges update` | `--add-consumer-accept-list=[ADD_CONSUMER_ACCEPT_LIST,...]` | FLAGS | Add new value to consumer\_accept\_list list. |
| `gcloud network-services multicast-group-ranges update` | `--clear-consumer-accept-list` | FLAGS | Clear consumer\_accept\_list value and set to empty list. |
| `gcloud network-services multicast-group-ranges update` | `--remove-consumer-accept-list=[REMOVE_CONSUMER_ACCEPT_LIST,...]` | FLAGS | Remove existing value from consumer\_accept\_list list. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`MULTICAST_GROUP_RANGE_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/network-services/multicast-group-ranges (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
