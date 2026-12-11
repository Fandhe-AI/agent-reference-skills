---
source: https://docs.cloud.google.com/sdk/gcloud/reference/network-services/multicast-domain-activations
---

# gcloud network-services multicast-domain-activations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud network-services multicast-domain-activations create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-services multicast-domain-activations create - create a
        multicast domain activation

SYNOPSIS
    gcloud network-services multicast-domain-activations create
        (MULTICAST_DOMAIN_ACTIVATION : --location=LOCATION)
        --multicast-domain=MULTICAST_DOMAIN [--async]
        [--description=DESCRIPTION] [--disable-placement-policy]
        [--labels=[KEY=VALUE,...]]
        [--aggr-egress-pps=AGGR_EGRESS_PPS
          : --aggr-ingress-pps=AGGR_INGRESS_PPS
          --avg-packet-size=AVG_PACKET_SIZE
          --max-per-group-ingress-pps=MAX_PER_GROUP_INGRESS_PPS
          --max-per-group-subscribers=MAX_PER_GROUP_SUBSCRIBERS]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a multicast domain activation in the specified location of the
    current project.

EXAMPLES
    Create a multicast domain activation with the name
    'my-multicast-domain-activation', multicast-domain 'path-to-md', and
    location 'zone'.

        $ gcloud network-services multicast-domain-activations create \
            my-multicast-domain-activation --multicast-domain=path-to-md \
            --location=zone \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Multicast domain activation resource - Name of the multicast domain
     activation to be created. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument multicast_domain_activation on the command line
        with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MULTICAST_DOMAIN_ACTIVATION
          ID of the multicast domain activation or fully qualified identifier
          for the multicast domain activation.

          To set the multicast_domain_activation attribute:
          + provide the argument multicast_domain_activation on the command
            line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument multicast_domain_activation on the command
            line with a fully specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     --multicast-domain=MULTICAST_DOMAIN
        The multicast domain to be used.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        The description for the multicast domain activation.

     --disable-placement-policy
        True to disable the use of the placement policy for this multicast
        domain activation.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --aggr-egress-pps=AGGR_EGRESS_PPS
        Aggregated egress Packet-Per-Second for all multicast groups in the
        domain in this zone.

     --aggr-ingress-pps=AGGR_INGRESS_PPS
        Aggregated ingress Packet-Per-Second for all multicast groups in the
        domain in this zone.

     --avg-packet-size=AVG_PACKET_SIZE
        Average packet size (defaults to 512 bytes).

     --max-per-group-ingress-pps=MAX_PER_GROUP_INGRESS_PPS
        Maximum ingress Packet-Per-Second for a single multicast group in this
        zone.

     --max-per-group-subscribers=MAX_PER_GROUP_SUBSCRIBERS
        Maximum number of subscribers for a single multicast group in this
        zone.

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

        $ gcloud alpha network-services multicast-domain-activations create

        $ gcloud beta network-services multicast-domain-activations create
```

### gcloud network-services multicast-domain-activations delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`MULTICAST_DOMAIN_ACTIVATION_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-services multicast-domain-activations delete - delete a
        multicast domain activation

SYNOPSIS
    gcloud network-services multicast-domain-activations delete
        (MULTICAST_DOMAIN_ACTIVATION : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a multicast domain activation in the specified location of the
    current project.

EXAMPLES
    To delete a multicast domain activation in the current project, run:

        $ gcloud network-services multicast-domain-activations delete \
            MULTICAST_DOMAIN_ACTIVATION_ID --location=zone \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Multicast domain activation resource - The multicast domain activation to
     delete. The arguments in this group can be used to specify the attributes
     of this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument multicast_domain_activation on the command line
        with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MULTICAST_DOMAIN_ACTIVATION
          ID of the multicast domain activation or fully qualified identifier
          for the multicast domain activation.

          To set the multicast_domain_activation attribute:
          + provide the argument multicast_domain_activation on the command
            line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument multicast_domain_activation on the command
            line with a fully specified name;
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

        $ gcloud alpha network-services multicast-domain-activations delete

        $ gcloud beta network-services multicast-domain-activations delete
```

### gcloud network-services multicast-domain-activations describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`MULTICAST_DOMAIN_ACTIVATION_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-services multicast-domain-activations describe - describe a
        multicast domain activation

SYNOPSIS
    gcloud network-services multicast-domain-activations describe
        (MULTICAST_DOMAIN_ACTIVATION : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Show details of a multicast domain activation in the specified location of
    the current project.

EXAMPLES
    To describe details of a multicast domain activation in the current project
    and location, run:

        $ gcloud network-services multicast-domain-activations describe \
            MULTICAST_DOMAIN_ACTIVATION_ID --location=zone \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Multicast domain activation resource - The multicast domain activation to
     display. The arguments in this group can be used to specify the attributes
     of this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument multicast_domain_activation on the command line
        with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MULTICAST_DOMAIN_ACTIVATION
          ID of the multicast domain activation or fully qualified identifier
          for the multicast domain activation.

          To set the multicast_domain_activation attribute:
          + provide the argument multicast_domain_activation on the command
            line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument multicast_domain_activation on the command
            line with a fully specified name;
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

        $ gcloud alpha network-services multicast-domain-activations describe

        $ gcloud beta network-services multicast-domain-activations describe
```

### gcloud network-services multicast-domain-activations list

```text
NAME
    gcloud network-services multicast-domain-activations list - list multicast
        domain activations

SYNOPSIS
    gcloud network-services multicast-domain-activations list
        --location=LOCATION [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all multicast domain activations in the specified location of the
    current project.

EXAMPLES
    To list multicast domain activations in the current project and location,
    run:

        $ gcloud network-services multicast-domain-activations list \
            --location=zone

REQUIRED FLAGS
     Location resource - The location of the multicast domains to display. This
     represents a Cloud resource. (NOTE) Some attributes are not given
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

        $ gcloud alpha network-services multicast-domain-activations list

        $ gcloud beta network-services multicast-domain-activations list
```

### gcloud network-services multicast-domain-activations update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`MULTICAST_DOMAIN_ACTIVATION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-services multicast-domain-activations update - update a
        multicast domain activation

SYNOPSIS
    gcloud network-services multicast-domain-activations update
        (MULTICAST_DOMAIN_ACTIVATION : --location=LOCATION) [--async]
        [--description=DESCRIPTION] [--update-labels=[KEY=VALUE,...]]
        [--aggr-egress-pps=AGGR_EGRESS_PPS --aggr-ingress-pps=AGGR_INGRESS_PPS
          --avg-packet-size=AVG_PACKET_SIZE
          --max-per-group-ingress-pps=MAX_PER_GROUP_INGRESS_PPS
          --max-per-group-subscribers=MAX_PER_GROUP_SUBSCRIBERS]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a multicast domain activation in the specified location of the
    current project.

EXAMPLES
    Update a multicast domain activation with the name
    MULTICAST_DOMAIN_ACTIVATION_ID and location zone.

        $ gcloud network-services multicast-domain-activations update \
            MULTICAST_DOMAIN_ACTIVATION_ID --aggr-egress-pps=10000 \
            --max-per-group-subscribers=10 --location=zone \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Multicast domain activation resource - Name of the multicast domain
     activation to be updated. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument multicast_domain_activation on the command line
        with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MULTICAST_DOMAIN_ACTIVATION
          ID of the multicast domain activation or fully qualified identifier
          for the multicast domain activation.

          To set the multicast_domain_activation attribute:
          + provide the argument multicast_domain_activation on the command
            line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument multicast_domain_activation on the command
            line with a fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        The description for the multicast domain activation.

     --update-labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to update. If a label exists, its value
        is modified. Otherwise, a new label is created.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --aggr-egress-pps=AGGR_EGRESS_PPS
        Aggregated egress packets per second for all multicast groups in the
        domain in this zone.

     --aggr-ingress-pps=AGGR_INGRESS_PPS
        Aggregated ingress Packet-Per-Second for all multicast groups in the
        domain in this zone.

     --avg-packet-size=AVG_PACKET_SIZE
        Average packet size (defaults to 512 bytes).

     --max-per-group-ingress-pps=MAX_PER_GROUP_INGRESS_PPS
        Maximum ingress Packet-Per-Second for a single multicast group in this
        zone.

     --max-per-group-subscribers=MAX_PER_GROUP_SUBSCRIBERS
        Maximum number of subscribers for a single multicast group in this
        zone.

     At most one of these can be specified:

       --clear-labels
          Remove all labels. If --update-labels is also specified then
          --clear-labels is applied first.

          For example, to remove all labels:

              $ gcloud network-services multicast-domain-activations update \
                --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud network-services multicast-domain-activations update \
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

API REFERENCE
    This command uses the networkservices/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/networking

NOTES
    These variants are also available:

        $ gcloud alpha network-services multicast-domain-activations update

        $ gcloud beta network-services multicast-domain-activations update
```

### gcloud beta network-services multicast-domain-activations create

```text
NAME
    gcloud beta network-services multicast-domain-activations create - create a
        multicast domain activation

SYNOPSIS
    gcloud beta network-services multicast-domain-activations create
        (MULTICAST_DOMAIN_ACTIVATION : --location=LOCATION)
        --multicast-domain=MULTICAST_DOMAIN [--async]
        [--description=DESCRIPTION] [--disable-placement-policy]
        [--labels=[KEY=VALUE,...]]
        [--aggr-egress-pps=AGGR_EGRESS_PPS
          : --aggr-ingress-pps=AGGR_INGRESS_PPS
          --avg-packet-size=AVG_PACKET_SIZE
          --max-per-group-ingress-pps=MAX_PER_GROUP_INGRESS_PPS
          --max-per-group-subscribers=MAX_PER_GROUP_SUBSCRIBERS]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-services multicast-domain-activations delete

```text
NAME
    gcloud beta network-services multicast-domain-activations delete - delete a
        multicast domain activation

SYNOPSIS
    gcloud beta network-services multicast-domain-activations delete
        (MULTICAST_DOMAIN_ACTIVATION : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-services multicast-domain-activations describe

```text
NAME
    gcloud beta network-services multicast-domain-activations describe -
        describe a multicast domain activation

SYNOPSIS
    gcloud beta network-services multicast-domain-activations describe
        (MULTICAST_DOMAIN_ACTIVATION : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-services multicast-domain-activations list

```text
NAME
    gcloud beta network-services multicast-domain-activations list - list
        multicast domain activations

SYNOPSIS
    gcloud beta network-services multicast-domain-activations list
        --location=LOCATION [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-services multicast-domain-activations update

```text
NAME
    gcloud beta network-services multicast-domain-activations update - update a
        multicast domain activation

SYNOPSIS
    gcloud beta network-services multicast-domain-activations update
        (MULTICAST_DOMAIN_ACTIVATION : --location=LOCATION) [--async]
        [--description=DESCRIPTION] [--update-labels=[KEY=VALUE,...]]
        [--aggr-egress-pps=AGGR_EGRESS_PPS --aggr-ingress-pps=AGGR_INGRESS_PPS
          --avg-packet-size=AVG_PACKET_SIZE
          --max-per-group-ingress-pps=MAX_PER_GROUP_INGRESS_PPS
          --max-per-group-subscribers=MAX_PER_GROUP_SUBSCRIBERS]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-services multicast-domain-activations create

```text
NAME
    gcloud alpha network-services multicast-domain-activations create - create
        a multicast domain activation

SYNOPSIS
    gcloud alpha network-services multicast-domain-activations create
        (MULTICAST_DOMAIN_ACTIVATION : --location=LOCATION)
        --multicast-domain=MULTICAST_DOMAIN [--async]
        [--description=DESCRIPTION] [--disable-placement-policy]
        [--labels=[KEY=VALUE,...]]
        [--aggr-egress-pps=AGGR_EGRESS_PPS
          : --aggr-ingress-pps=AGGR_INGRESS_PPS
          --avg-packet-size=AVG_PACKET_SIZE
          --max-per-group-ingress-pps=MAX_PER_GROUP_INGRESS_PPS
          --max-per-group-subscribers=MAX_PER_GROUP_SUBSCRIBERS]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-services multicast-domain-activations delete

```text
NAME
    gcloud alpha network-services multicast-domain-activations delete - delete
        a multicast domain activation

SYNOPSIS
    gcloud alpha network-services multicast-domain-activations delete
        (MULTICAST_DOMAIN_ACTIVATION : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-services multicast-domain-activations describe

```text
NAME
    gcloud alpha network-services multicast-domain-activations describe -
        describe a multicast domain activation

SYNOPSIS
    gcloud alpha network-services multicast-domain-activations describe
        (MULTICAST_DOMAIN_ACTIVATION : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-services multicast-domain-activations list

```text
NAME
    gcloud alpha network-services multicast-domain-activations list - list
        multicast domain activations

SYNOPSIS
    gcloud alpha network-services multicast-domain-activations list
        --location=LOCATION [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-services multicast-domain-activations update

```text
NAME
    gcloud alpha network-services multicast-domain-activations update - update
        a multicast domain activation

SYNOPSIS
    gcloud alpha network-services multicast-domain-activations update
        (MULTICAST_DOMAIN_ACTIVATION : --location=LOCATION) [--async]
        [--description=DESCRIPTION] [--update-labels=[KEY=VALUE,...]]
        [--aggr-egress-pps=AGGR_EGRESS_PPS --aggr-ingress-pps=AGGR_INGRESS_PPS
          --avg-packet-size=AVG_PACKET_SIZE
          --max-per-group-ingress-pps=MAX_PER_GROUP_INGRESS_PPS
          --max-per-group-subscribers=MAX_PER_GROUP_SUBSCRIBERS]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud network-services multicast-domain-activations create` | `MULTICAST_DOMAIN_ACTIVATION` | POSITIONAL ARGUMENTS | ID of the multicast domain activation or fully qualified identifier for the multicast domain activation. |
| `gcloud network-services multicast-domain-activations create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud network-services multicast-domain-activations create` | `--multicast-domain=MULTICAST_DOMAIN` | REQUIRED FLAGS | The multicast domain to be used. |
| `gcloud network-services multicast-domain-activations create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-services multicast-domain-activations create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | The description for the multicast domain activation. |
| `gcloud network-services multicast-domain-activations create` | `--disable-placement-policy` | OPTIONAL FLAGS | True to disable the use of the placement policy for this multicast domain activation. |
| `gcloud network-services multicast-domain-activations create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud network-services multicast-domain-activations create` | `--aggr-egress-pps=AGGR_EGRESS_PPS` | OPTIONAL FLAGS | Aggregated egress Packet-Per-Second for all multicast groups in the domain in this zone. |
| `gcloud network-services multicast-domain-activations create` | `--aggr-ingress-pps=AGGR_INGRESS_PPS` | OPTIONAL FLAGS | Aggregated ingress Packet-Per-Second for all multicast groups in the domain in this zone. |
| `gcloud network-services multicast-domain-activations create` | `--avg-packet-size=AVG_PACKET_SIZE` | OPTIONAL FLAGS | Average packet size (defaults to 512 bytes). |
| `gcloud network-services multicast-domain-activations create` | `--max-per-group-ingress-pps=MAX_PER_GROUP_INGRESS_PPS` | OPTIONAL FLAGS | Maximum ingress Packet-Per-Second for a single multicast group in this zone. |
| `gcloud network-services multicast-domain-activations create` | `--max-per-group-subscribers=MAX_PER_GROUP_SUBSCRIBERS` | OPTIONAL FLAGS | Maximum number of subscribers for a single multicast group in this zone. |
| `gcloud network-services multicast-domain-activations delete` | `MULTICAST_DOMAIN_ACTIVATION` | POSITIONAL ARGUMENTS | ID of the multicast domain activation or fully qualified identifier for the multicast domain activation. |
| `gcloud network-services multicast-domain-activations delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud network-services multicast-domain-activations delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-services multicast-domain-activations describe` | `MULTICAST_DOMAIN_ACTIVATION` | POSITIONAL ARGUMENTS | ID of the multicast domain activation or fully qualified identifier for the multicast domain activation. |
| `gcloud network-services multicast-domain-activations describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud network-services multicast-domain-activations list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud network-services multicast-domain-activations list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud network-services multicast-domain-activations list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud network-services multicast-domain-activations list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud network-services multicast-domain-activations list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud network-services multicast-domain-activations list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud network-services multicast-domain-activations update` | `MULTICAST_DOMAIN_ACTIVATION` | POSITIONAL ARGUMENTS | ID of the multicast domain activation or fully qualified identifier for the multicast domain activation. |
| `gcloud network-services multicast-domain-activations update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud network-services multicast-domain-activations update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-services multicast-domain-activations update` | `--description=DESCRIPTION` | FLAGS | The description for the multicast domain activation. |
| `gcloud network-services multicast-domain-activations update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud network-services multicast-domain-activations update` | `--aggr-egress-pps=AGGR_EGRESS_PPS` | FLAGS | Aggregated egress packets per second for all multicast groups in the domain in this zone. |
| `gcloud network-services multicast-domain-activations update` | `--aggr-ingress-pps=AGGR_INGRESS_PPS` | FLAGS | Aggregated ingress Packet-Per-Second for all multicast groups in the domain in this zone. |
| `gcloud network-services multicast-domain-activations update` | `--avg-packet-size=AVG_PACKET_SIZE` | FLAGS | Average packet size (defaults to 512 bytes). |
| `gcloud network-services multicast-domain-activations update` | `--max-per-group-ingress-pps=MAX_PER_GROUP_INGRESS_PPS` | FLAGS | Maximum ingress Packet-Per-Second for a single multicast group in this zone. |
| `gcloud network-services multicast-domain-activations update` | `--max-per-group-subscribers=MAX_PER_GROUP_SUBSCRIBERS` | FLAGS | Maximum number of subscribers for a single multicast group in this zone. |
| `gcloud network-services multicast-domain-activations update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud network-services multicast-domain-activations update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`MULTICAST_DOMAIN_ACTIVATION_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/network-services/multicast-domain-activations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
