---
source: https://docs.cloud.google.com/sdk/gcloud/reference/network-connectivity/spokes/gateways
---

# gcloud network-connectivity spokes gateways

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud network-connectivity spokes gateways advertised-routes create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`GATEWAY_ADVERTISED_ROUTE_ID`, `SPOKE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-connectivity spokes gateways advertised-routes create -
        create a new gateway advertised route

SYNOPSIS
    gcloud network-connectivity spokes gateways advertised-routes create
        (GATEWAY_ADVERTISED_ROUTE : --region=REGION --spoke=SPOKE)
        --advertise-to-hub --ip-range=IP_RANGE [--async]
        [--description=DESCRIPTION] [--labels=[KEY=VALUE,...]]
        [--priority=PRIORITY] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new gateway advertised route with the given name.

EXAMPLES
    Create an advertised route with name GATEWAY_ADVERTISED_ROUTE_ID for gateway spoke SPOKE_ID
    in region us-central1:

        $ gcloud network-connectivity spokes gateways advertised-routes \
            create GATEWAY_ADVERTISED_ROUTE_ID --spoke=SPOKE_ID --region=us-central1 \
            --ip-range=10.0.1.0/24 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     GatewayAdvertisedRoute resource - Name of the gateway advertised route to
     be created. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument gateway_advertised_route on the command line
        with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       GATEWAY_ADVERTISED_ROUTE
          ID of the gatewayAdvertisedRoute or fully qualified identifier for
          the gatewayAdvertisedRoute.

          To set the gateway_advertised_route attribute:
          + provide the argument gateway_advertised_route on the command
            line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          The location Id.

          To set the region attribute:
          + provide the argument gateway_advertised_route on the command line
            with a fully specified name;
          + provide the argument --region on the command line.

       --spoke=SPOKE
          Id of the spoke.

          To set the spoke attribute:
          + provide the argument gateway_advertised_route on the command line
            with a fully specified name;
          + provide the argument --spoke on the command line.

REQUIRED FLAGS
     --advertise-to-hub
        The gateway should advertise this route toward the hub.

     --ip-range=IP_RANGE
        Advertise this IP range.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        Description of the advertised route to be created.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

     --priority=PRIORITY
        This route's priority. Must be between 0 and 65335.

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

        $ gcloud beta network-connectivity spokes gateways \
            advertised-routes create
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud network-connectivity spokes gateways advertised-routes create GATEWAY_ADVERTISED_ROUTE_ID \
    --spoke=SPOKE_ID \
    --region=us-central1 \
    --ip-range=10.0.1.0/24 \
    --advertise-to-hub \
    --project=PROJECT_ID
```

### gcloud network-connectivity spokes gateways advertised-routes delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`GATEWAY_ADVERTISED_ROUTE_ID`, `SPOKE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-connectivity spokes gateways advertised-routes delete -
        delete a gateway advertised route

SYNOPSIS
    gcloud network-connectivity spokes gateways advertised-routes delete
        (GATEWAY_ADVERTISED_ROUTE : --region=REGION --spoke=SPOKE) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete the specified advertised route for a gateway spoke.

EXAMPLES
    To delete an advertised route with name GATEWAY_ADVERTISED_ROUTE_ID for spoke SPOKE_ID in
    region us-central1, run:

        $ gcloud network-connectivity spokes gateways advertised-routes \
            delete GATEWAY_ADVERTISED_ROUTE_ID --region=us-central1 --spoke=SPOKE_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     GatewayAdvertisedRoute resource - Name of the advertised route to be
     deleted. The arguments in this group can be used to specify the attributes
     of this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument gateway_advertised_route on the command line
        with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       GATEWAY_ADVERTISED_ROUTE
          ID of the gatewayAdvertisedRoute or fully qualified identifier for
          the gatewayAdvertisedRoute.

          To set the gateway_advertised_route attribute:
          + provide the argument gateway_advertised_route on the command
            line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          The location Id.

          To set the region attribute:
          + provide the argument gateway_advertised_route on the command line
            with a fully specified name;
          + provide the argument --region on the command line.

       --spoke=SPOKE
          Id of the spoke.

          To set the spoke attribute:
          + provide the argument gateway_advertised_route on the command line
            with a fully specified name;
          + provide the argument --spoke on the command line.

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
    This command uses the networkconnectivity/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/network-connectivity/docs/reference/networkconnectivity/rest

NOTES
    This variant is also available:

        $ gcloud beta network-connectivity spokes gateways \
            advertised-routes delete
```

### gcloud network-connectivity spokes gateways advertised-routes describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`GATEWAY_ADVERTISED_ROUTE_ID`, `SPOKE_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-connectivity spokes gateways advertised-routes describe -
        describe a gateway advertised route

SYNOPSIS
    gcloud network-connectivity spokes gateways advertised-routes describe
        (GATEWAY_ADVERTISED_ROUTE : --region=REGION --spoke=SPOKE)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Retrieve and display details about a gateway advertised route.

EXAMPLES
    To display details about a gateway advertised route named GATEWAY_ADVERTISED_ROUTE_ID, run:

        $ gcloud network-connectivity spokes gateways advertised-routes \
            describe GATEWAY_ADVERTISED_ROUTE_ID --region=us-central1 --spoke=SPOKE_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     GatewayAdvertisedRoute resource - Name of the gateway advertised route to
     be described. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument gateway_advertised_route on the command line
        with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       GATEWAY_ADVERTISED_ROUTE
          ID of the gatewayAdvertisedRoute or fully qualified identifier for
          the gatewayAdvertisedRoute.

          To set the gateway_advertised_route attribute:
          + provide the argument gateway_advertised_route on the command
            line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          The location Id.

          To set the region attribute:
          + provide the argument gateway_advertised_route on the command line
            with a fully specified name;
          + provide the argument --region on the command line.

       --spoke=SPOKE
          Id of the spoke.

          To set the spoke attribute:
          + provide the argument gateway_advertised_route on the command line
            with a fully specified name;
          + provide the argument --spoke on the command line.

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

        $ gcloud beta network-connectivity spokes gateways \
            advertised-routes describe
```

### gcloud network-connectivity spokes gateways advertised-routes list

```text
NAME
    gcloud network-connectivity spokes gateways advertised-routes list - list
        gateway advertised routes

SYNOPSIS
    gcloud network-connectivity spokes gateways advertised-routes list
        [--region=REGION --spoke=SPOKE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Retrieve and display a list of advertised routes for the specified gateway
    spoke.

EXAMPLES
    To list all advertised routes across all gateway spokes, run:

        $ gcloud network-connectivity spokes gateways advertised-routes \
            list --region=- --spoke=-

    To list advertised routes for all gateway spokes in region us-central1,
    run:

        $ gcloud network-connectivity spokes gateways advertised-routes \
            list --region=us-central1

    To list all advertised routes for spoke my-gateway, run:

        $ gcloud network-connectivity spokes gateways advertised-routes \
            list --region=us-central1 --spoke=my-gateway

FLAGS
     Spoke resource - A gateway spoke. Use this flag to filter the list of
     advertised routes to a specific spoke. Use ``-`` to specify all spokes.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --spoke on the command line with a fully
        specified name;
      * if spoke is empty, will use the wildcard '-' to list all spokes with
        a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --region=REGION
        The location ID.

        To set the region attribute:
        * provide the argument --spoke on the command line with a fully
          specified name;
        * if spoke is empty, will use the wildcard '-' to list all spokes
          with a fully specified name;
        * provide the argument --region on the command line;
        * use default wildcard location .

     --spoke=SPOKE
        ID of the spoke or fully qualified identifier for the spoke.

        To set the spoke attribute:
        * provide the argument --spoke on the command line;
        * if spoke is empty, will use the wildcard '-' to list all spokes.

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

        $ gcloud beta network-connectivity spokes gateways \
            advertised-routes list
```

### gcloud network-connectivity spokes gateways create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-connectivity spokes gateways create - create a new Gateway
        spoke

SYNOPSIS
    gcloud network-connectivity spokes gateways create SPOKE
        --capacity=CAPACITY --group=GROUP --hub=HUB
        --ip-range-reservations=[CIDR_RANGE,...] --region=REGION [--async]
        [--description=DESCRIPTION] [--labels=[KEY=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new Gateway spoke.

EXAMPLES
    To create a Gateway spoke named myspoke in us-central1, with a capacity of
    10 Gbps and IP range reservations of 10.1.0.0/23, run:

        $ gcloud network-connectivity spokes gateways create myspoke \
             --hub=my-hub --region us-central1 --group gateways \
             --capacity 10g --ip-range-reservations 10.1.0.0/23 \
             --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Spoke resource - Name of the spoke to create. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument spoke on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument spoke on the command line with a fully specified
        name;
      * provide the argument --region on the command line.

     This must be specified.

       SPOKE
          ID of the spoke or fully qualified identifier for the spoke.

          To set the spoke attribute:
          + provide the argument spoke on the command line.

REQUIRED FLAGS
     --capacity=CAPACITY
        Set the capacity of the gateway in Gbps. CAPACITY must be one of:

         10g
            Gateway will have capacity of 10 Gbps
         1g
            Gateway will have capacity of 1 Gbps

     --group=GROUP
        Group that the spoke will be part of. The group must already exist.

     --hub=HUB
        Hub that the spoke will attach to. The hub must already exist.

     --ip-range-reservations=[CIDR_RANGE,...]
        The IP range reservation for the spoke.

     --region=REGION
        A Google Cloud region. To see the names of regions, see Viewing a list
        of available regions
        (https://cloud.google.com/compute/docs/regions-zones/viewing-regions-zones#viewing_a_list_of_available_regions).

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        Description of the spoke to create.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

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

        $ gcloud beta network-connectivity spokes gateways create
```

### gcloud network-connectivity spokes gateways update

Adapted (not in the official docs): in this help text, the `--clear-labels` example in the flag descriptions that `gcloud help` writes on one line with the command adds the arguments that the SYNOPSIS requires and the target project (`SPOKE_ID --region=REGION --project=PROJECT_ID`); the other `--clear-labels` example is left verbatim (Notes); the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SPOKE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-connectivity spokes gateways update - update a Gateway spoke

SYNOPSIS
    gcloud network-connectivity spokes gateways update
        (SPOKE : --region=REGION) [--async] [--capacity=CAPACITY]
        [--description=DESCRIPTION] [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update the details of a Gateway spoke.

EXAMPLES
    To update the description of a Gateway spoke named SPOKE_ID, run:

        $ gcloud network-connectivity spokes gateways update SPOKE_ID \
            --region=us-central1 --description="new spoke description" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Spoke resource - Name of the spoke to update. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument spoke on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SPOKE
          ID of the spoke or fully qualified identifier for the spoke.

          To set the spoke attribute:
          + provide the argument spoke on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          The location Id.

          To set the region attribute:
          + provide the argument spoke on the command line with a fully
            specified name;
          + provide the argument --region on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --capacity=CAPACITY
        New gateway capacity of the spoke. CAPACITY must be one of: 10g, 1g.

     --description=DESCRIPTION
        New description of the spoke.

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

              $ gcloud network-connectivity spokes gateways update SPOKE_ID --region=REGION --project=PROJECT_ID --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud network-connectivity spokes gateways update \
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
    This command uses the networkconnectivity/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/network-connectivity/docs/reference/networkconnectivity/rest

NOTES
    This variant is also available:

        $ gcloud beta network-connectivity spokes gateways update
```

### gcloud beta network-connectivity spokes gateways advertised-routes create

```text
NAME
    gcloud beta network-connectivity spokes gateways advertised-routes create -
        create a new gateway advertised route

SYNOPSIS
    gcloud beta network-connectivity spokes gateways advertised-routes create
        (GATEWAY_ADVERTISED_ROUTE : --region=REGION --spoke=SPOKE)
        --advertise-to-hub --ip-range=IP_RANGE [--async]
        [--description=DESCRIPTION] [--labels=[KEY=VALUE,...]]
        [--priority=PRIORITY] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-connectivity spokes gateways advertised-routes delete

```text
NAME
    gcloud beta network-connectivity spokes gateways advertised-routes delete -
        delete a gateway advertised route

SYNOPSIS
    gcloud beta network-connectivity spokes gateways advertised-routes delete
        (GATEWAY_ADVERTISED_ROUTE : --region=REGION --spoke=SPOKE) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-connectivity spokes gateways advertised-routes describe

```text
NAME
    gcloud beta network-connectivity spokes gateways advertised-routes describe
        - describe a gateway advertised route

SYNOPSIS
    gcloud beta network-connectivity spokes gateways advertised-routes describe
        (GATEWAY_ADVERTISED_ROUTE : --region=REGION --spoke=SPOKE)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-connectivity spokes gateways advertised-routes list

```text
NAME
    gcloud beta network-connectivity spokes gateways advertised-routes list -
        list gateway advertised routes

SYNOPSIS
    gcloud beta network-connectivity spokes gateways advertised-routes list
        [--region=REGION --spoke=SPOKE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-connectivity spokes gateways create

```text
NAME
    gcloud beta network-connectivity spokes gateways create - create a new
        Gateway spoke

SYNOPSIS
    gcloud beta network-connectivity spokes gateways create SPOKE
        --capacity=CAPACITY --group=GROUP --hub=HUB
        --ip-range-reservations=[CIDR_RANGE,...] --region=REGION [--async]
        [--description=DESCRIPTION] [--labels=[KEY=VALUE,...]]
        [--landing-network=LANDING_NETWORK] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-connectivity spokes gateways update

```text
NAME
    gcloud beta network-connectivity spokes gateways update - update a Gateway
        spoke

SYNOPSIS
    gcloud beta network-connectivity spokes gateways update
        (SPOKE : --region=REGION) [--async] [--capacity=CAPACITY]
        [--description=DESCRIPTION] [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud network-connectivity spokes gateways advertised-routes create` | `GATEWAY_ADVERTISED_ROUTE` | POSITIONAL ARGUMENTS | ID of the gatewayAdvertisedRoute or fully qualified identifier for the gatewayAdvertisedRoute. |
| `gcloud network-connectivity spokes gateways advertised-routes create` | `--region=REGION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud network-connectivity spokes gateways advertised-routes create` | `--spoke=SPOKE` | POSITIONAL ARGUMENTS | Id of the spoke. |
| `gcloud network-connectivity spokes gateways advertised-routes create` | `--advertise-to-hub` | REQUIRED FLAGS | The gateway should advertise this route toward the hub. |
| `gcloud network-connectivity spokes gateways advertised-routes create` | `--ip-range=IP_RANGE` | REQUIRED FLAGS | Advertise this IP range. |
| `gcloud network-connectivity spokes gateways advertised-routes create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-connectivity spokes gateways advertised-routes create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Description of the advertised route to be created. |
| `gcloud network-connectivity spokes gateways advertised-routes create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud network-connectivity spokes gateways advertised-routes create` | `--priority=PRIORITY` | OPTIONAL FLAGS | This route's priority. |
| `gcloud network-connectivity spokes gateways advertised-routes delete` | `GATEWAY_ADVERTISED_ROUTE` | POSITIONAL ARGUMENTS | ID of the gatewayAdvertisedRoute or fully qualified identifier for the gatewayAdvertisedRoute. |
| `gcloud network-connectivity spokes gateways advertised-routes delete` | `--region=REGION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud network-connectivity spokes gateways advertised-routes delete` | `--spoke=SPOKE` | POSITIONAL ARGUMENTS | Id of the spoke. |
| `gcloud network-connectivity spokes gateways advertised-routes delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-connectivity spokes gateways advertised-routes describe` | `GATEWAY_ADVERTISED_ROUTE` | POSITIONAL ARGUMENTS | ID of the gatewayAdvertisedRoute or fully qualified identifier for the gatewayAdvertisedRoute. |
| `gcloud network-connectivity spokes gateways advertised-routes describe` | `--region=REGION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud network-connectivity spokes gateways advertised-routes describe` | `--spoke=SPOKE` | POSITIONAL ARGUMENTS | Id of the spoke. |
| `gcloud network-connectivity spokes gateways advertised-routes list` | `--region=REGION` | FLAGS | The location ID. |
| `gcloud network-connectivity spokes gateways advertised-routes list` | `--spoke=SPOKE` | FLAGS | ID of the spoke or fully qualified identifier for the spoke. |
| `gcloud network-connectivity spokes gateways advertised-routes list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud network-connectivity spokes gateways advertised-routes list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud network-connectivity spokes gateways advertised-routes list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud network-connectivity spokes gateways advertised-routes list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud network-connectivity spokes gateways create` | `SPOKE` | POSITIONAL ARGUMENTS | ID of the spoke or fully qualified identifier for the spoke. |
| `gcloud network-connectivity spokes gateways create` | `--capacity=CAPACITY` | REQUIRED FLAGS | Set the capacity of the gateway in Gbps. |
| `gcloud network-connectivity spokes gateways create` | `--group=GROUP` | REQUIRED FLAGS | Group that the spoke will be part of. |
| `gcloud network-connectivity spokes gateways create` | `--hub=HUB` | REQUIRED FLAGS | Hub that the spoke will attach to. |
| `gcloud network-connectivity spokes gateways create` | `--ip-range-reservations=[CIDR_RANGE,...]` | REQUIRED FLAGS | The IP range reservation for the spoke. |
| `gcloud network-connectivity spokes gateways create` | `--region=REGION` | REQUIRED FLAGS | A Google Cloud region. |
| `gcloud network-connectivity spokes gateways create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-connectivity spokes gateways create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Description of the spoke to create. |
| `gcloud network-connectivity spokes gateways create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud network-connectivity spokes gateways update` | `SPOKE` | POSITIONAL ARGUMENTS | ID of the spoke or fully qualified identifier for the spoke. |
| `gcloud network-connectivity spokes gateways update` | `--region=REGION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud network-connectivity spokes gateways update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-connectivity spokes gateways update` | `--capacity=CAPACITY` | FLAGS | New gateway capacity of the spoke. |
| `gcloud network-connectivity spokes gateways update` | `--description=DESCRIPTION` | FLAGS | New description of the spoke. |
| `gcloud network-connectivity spokes gateways update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud network-connectivity spokes gateways update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud network-connectivity spokes gateways update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`GATEWAY_ADVERTISED_ROUTE_ID`, `SPOKE_ID`), also in their descriptions.
- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud network-connectivity spokes gateways update` (added: `SPOKE_ID --region=REGION --project=PROJECT_ID`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); this page adds them to the examples that `gcloud help` writes on one line with the command, as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values. The other `--clear-labels` examples (one in `gcloud network-connectivity spokes gateways update`) are left verbatim and also omit them; add the same arguments when you run one.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `advertised-routes create` example omits `--advertise-to-hub`, which the SYNOPSIS and REQUIRED FLAGS list as required (gcloud 593.0.0: "Exactly one of --advertise-to-hub must be specified."); the flag takes no value ("The gateway should advertise this route toward the hub"), so the runnable form adds `--advertise-to-hub`.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/network-connectivity/spokes/gateways (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
