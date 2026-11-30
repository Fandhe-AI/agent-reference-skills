---
source: https://docs.cloud.google.com/sdk/gcloud/reference/vmware/private-connections
---

# gcloud vmware private-connections

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud vmware private-connections create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SERVICE_NETWORK_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires, also in its description; the `--service-network` description names the `--type` choice `NETAPP_CLOUD_VOLUMES` (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vmware private-connections create - create a Google Cloud Private
        Connection

SYNOPSIS
    gcloud vmware private-connections create
        (PRIVATE_CONNECTION : --location=LOCATION)
        --service-project=SERVICE_PROJECT --type=TYPE
        --vmware-engine-network=VMWARE_ENGINE_NETWORK [--async]
        [--description=DESCRIPTION] [--routing-mode=ROUTING_MODE]
        [--service-network=SERVICE_NETWORK] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Creates a new private connection to connect VMware Engine Network to the
    specified VPC network. This establishes private IP connectivity between the
    VPC network and all the VMware Private Clouds attached to the VMware Engine
    Network. Private connection creation is considered finished when the
    connection is in ACTIVE state. Check the progress of the private connection
    using gcloud vmware private-connections list.

EXAMPLES
    To create a Private Connection of type PRIVATE_SERVICE_ACCESS, first obtain
    the service-project by listing vpc-peerings, run:

        $ gcloud compute networks peerings list --network=my-vpc \
            --project=PROJECT_ID

    where my-vpc is the VPC on which a private service access connection is
    created and project is the one in which the private connection will be
    created.

    The response will be of this format:

    NAME NETWORK PEER_PROJECT

    servicenetworking-googleapis-com my-vpc td096d594ece09650-tp

    The PEER_PROJECT field in the output of the command will provide the value
    for the service-project required for creating the private connection.

    To create a Private Connection called my-private-connection of type
    PRIVATE_SERVICE_ACCESS in project PROJECT_ID and region us-west1 with
    routing_mode REGIONAL to connect service networking VPC from project
    td096d594ece09650-tp to legacy VMware Engine Network us-west1-default, run:

        $ gcloud vmware private-connections create my-private-connection \
            --location=us-west1 --project=PROJECT_ID \
            --vmware-engine-network=us-west1-default \
            --description="A short description for the new private \
        connection" --routing-mode=REGIONAL \
            --service-project=td096d594ece09650-tp \
            --type=PRIVATE_SERVICE_ACCESS

    Or:

        $ gcloud vmware private-connections create my-private-connection \
            --vmware-engine-network=us-west1-default \
            --description="A short description for the new private \
        connection" --routing-mode=REGIONAL \
            --service-project=td096d594ece09650-tp \
            --type=PRIVATE_SERVICE_ACCESS \
            --project=PROJECT_ID \
            --location=LOCATION

        In the second example, the project and the location are passed with
        --project and --location. When a flag is omitted, the project and
        location are taken from gcloud properties core/project and
        compute/region, respectively.

    To create a Private Connection called my-private-connection of type
    THIRD_PARTY_SERVICE in project PROJECT_ID and region us-west1 to connect
    VPC SERVICE_NETWORK_ID from project td096d594ece09650-tp to legacy VMware
    Engine Network us-west1-default, run:

        $ gcloud vmware private-connections create my-private-connection \
            --location=us-west1 --project=PROJECT_ID \
            --vmware-engine-network=us-west1-default \
            --description="A short description for the new private \
        connection" --service-network=SERVICE_NETWORK_ID \
            --service-project=td096d594ece09650-tp \
            --type=THIRD_PARTY_SERVICE

    Or:

        $ gcloud vmware private-connections create my-private-connection \
            --vmware-engine-network=us-west1-default \
            --description="A short description for the new private \
        connection" --service-network=SERVICE_NETWORK_ID \
            --service-project=td096d594ece09650-tp \
            --type=THIRD_PARTY_SERVICE \
            --project=PROJECT_ID \
            --location=LOCATION

        In the above example, the project and the location are passed with
        --project and --location. When a flag is omitted, the project and
        location are taken from gcloud properties core/project and
        compute/region, respectively.

    If you try to create a private connection of type=THIRD_PARTY_SERVICE, and
    do not provide the service-network field, an error will be thrown with the
    message:

    Missing required argument [--service-network]: For private connection of
    type THIRD_PARTY_SERVICE, service-network field is required

POSITIONAL ARGUMENTS
     Private Connection resource - private_connection. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument private_connection on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       PRIVATE_CONNECTION
          ID of the Private Connection or fully qualified identifier for the
          Private Connection.

          To set the private-connection attribute:
          + provide the argument private_connection on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The resource name of the location.

          To set the location attribute:
          + provide the argument private_connection on the command line with
            a fully specified name;
          + provide the argument --location on the command line;
          + set the property compute/region.

REQUIRED FLAGS
     --service-project=SERVICE_PROJECT
        Project ID or project number of the service network.

     --type=TYPE
        Type of private connection. TYPE must be one of:

         DELL_POWERSCALE
            Peering connection used for connecting to Dell PowerScale.
         NETAPP_CLOUD_VOLUMES
            Peering connection used for connecting to NetApp Cloud Volumes.
         PRIVATE_SERVICE_ACCESS
            Peering connection used for establishing private services access
            (https://cloud.google.com/vpc/docs/private-services-access).
         THIRD_PARTY_SERVICE
            Peering connection used for connecting to third-party services.
            Most third-party services require manual setup of reverse peering
            on the VPC network associated with the third-party service.

     --vmware-engine-network=VMWARE_ENGINE_NETWORK
        Resource ID of the legacy VMware Engine network. Provide the
        {vmware_engine_network_id}, which will be in the form of
        {location}-default. The {location} is the same as the location
        specified in the private connection resource.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is True. Enabled by default, use --no-async to
        disable.

     --description=DESCRIPTION
        Text describing the private connection.

     --routing-mode=ROUTING_MODE
        Type of the routing mode. Default value is set to GLOBAL. For
        type=PRIVATE_SERVICE_ACCESS, this field can be set to GLOBAL or
        REGIONAL, for other types only GLOBAL is supported. ROUTING_MODE must
        be one of: GLOBAL, REGIONAL.

     --service-network=SERVICE_NETWORK
        Resource ID of the service network to connect with the VMware Engine
        network to create a private connection.
        * For type=PRIVATE_SERVICE_ACCESS, this field represents service
          networking VPC. In this case the field value will be automatically
          set to servicenetworking and cannot be changed.
        * For type=NETAPP_CLOUD_VOLUMES, this field represents NetApp service
          VPC. In this case the field value will be automatically set to
          netapp-tenant-vpc and cannot be changed.
        * For type=DELL_POWERSCALE, this field represents Dell service VPC.
          In this case the field value will be automatically set to
          dell-tenant-vpc and cannot be changed.
        * For type=THIRD_PARTY_SERVICE, this field could represent a consumer
          VPC or any other producer VPC to which the VMware Engine Network
          needs to be connected. service-network field is required for this
          type.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud vmware private-connections delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PRIVATE_CONNECTION_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vmware private-connections delete - delete a Google Cloud Private
        Connection

SYNOPSIS
    gcloud vmware private-connections delete
        (PRIVATE_CONNECTION : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Private Connection. When a private connection is deleted for a
    VMware Engine network, the connected network becomes inaccessible to that
    VMware Engine network.

EXAMPLES
    To delete a Private Connection resource called PRIVATE_CONNECTION_ID in
    project PROJECT_ID and region us-west1, run:

        $ gcloud vmware private-connections delete PRIVATE_CONNECTION_ID \
            --location=us-west1 --project=PROJECT_ID

    Or:

        $ gcloud vmware private-connections delete PRIVATE_CONNECTION_ID \
            --project=PROJECT_ID \
            --location=LOCATION

    In the second example, the project and the location are passed with
    --project and --location. When a flag is omitted, the project and the
    location is taken from gcloud properties core/project and compute/region,
    respectively.

POSITIONAL ARGUMENTS
     Private Connection resource - private_connection. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument private_connection on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       PRIVATE_CONNECTION
          ID of the Private Connection or fully qualified identifier for the
          Private Connection.

          To set the private-connection attribute:
          + provide the argument private_connection on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The resource name of the location.

          To set the location attribute:
          + provide the argument private_connection on the command line with
            a fully specified name;
          + provide the argument --location on the command line;
          + set the property compute/region.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is True. Enabled by default, use --no-async to
        disable.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud vmware private-connections describe

Adapted (not in the official docs): in this help text, the description of the `describe` example names the --project / --location flags that the example passes (Notes); the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PRIVATE_CONNECTION_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires with the short ID, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vmware private-connections describe - describe a Google Cloud
        Private Connection

SYNOPSIS
    gcloud vmware private-connections describe
        (PRIVATE_CONNECTION : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a Private Connection by its resource name. It contains details of
    the private connection, such as service_network, vmware_engine_network,
    routing_mode and state.

EXAMPLES
    To get the information about a private connection resource called
    PRIVATE_CONNECTION_ID in project PROJECT_ID and region us-west1, run:

        $ gcloud vmware private-connections describe PRIVATE_CONNECTION_ID \
            --location=us-west1 --project=PROJECT_ID

    Or:

        $ gcloud vmware private-connections describe PRIVATE_CONNECTION_ID \
            --project=PROJECT_ID \
            --location=LOCATION

    In the second example, the project and the location are passed with
    --project and --location. When a flag is omitted, the project and location
    are taken from gcloud properties core/project and compute/region,
    respectively.

POSITIONAL ARGUMENTS
     Private Connection resource - private_connection. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument private_connection on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       PRIVATE_CONNECTION
          ID of the Private Connection or fully qualified identifier for the
          Private Connection.

          To set the private-connection attribute:
          + provide the argument private_connection on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The resource name of the location.

          To set the location attribute:
          + provide the argument private_connection on the command line with
            a fully specified name;
          + provide the argument --location on the command line;
          + set the property compute/region.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud vmware private-connections list

Adapted (not in the official docs): in this help text, the description of the `list` example says "newest to oldest", the order that `--sort-by=~create_time` gives (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vmware private-connections list - list Google Cloud Private
        Connections

SYNOPSIS
    gcloud vmware private-connections list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Lists VMware Engine private connections.

EXAMPLES
    To list private connections in project my-project and region us-west1
    sorted from newest to oldest, run:

        $ gcloud vmware private-connections list --location=us-west1 \
            --project=my-project --sort-by=~create_time

    Or:

        $ gcloud vmware private-connections list --sort-by=~create_time

    In the second example, the project and the location are taken from gcloud
    properties core/project and compute/region, respectively.

    To list private connections in project my-project from all regions, run:

        $ gcloud vmware private-connections list --location=- \
            --project=my-project

    Or:

        $ gcloud vmware private-connections list --location=-

    In the last example, the project is taken from gcloud properties
    core/project.

FLAGS
     Regional location resource - location. This represents a Cloud resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * set the property compute/region with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the regional location or fully qualified identifier for the
        regional location.

        To set the location attribute:
        * provide the argument --location on the command line;
        * set the property compute/region.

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
```

### gcloud vmware private-connections routes list

Adapted (not in the official docs): in this help text, the description of the `list` example names the --project / --location flags that the example passes (Notes); the `list` example adds `--location=LOCATION`, which the SYNOPSIS requires with the short ID (the project is left as the help gives it) (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vmware private-connections routes list - list Google Cloud private
        connection peering routes

SYNOPSIS
    gcloud vmware private-connections routes list
        (--private-connection=PRIVATE_CONNECTION : --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Lists the private connection routes exchanged over a peering connection.

EXAMPLES
    To list all the peering routes of private connection called
    my-private-connection in project my-project and region us-west1, run:

        $ gcloud vmware private-connections routes list \
            --private-connection=my-private-connection --location=us-west1 \
            --project=my-project

    Or:

        $ gcloud vmware private-connections routes list \
            --private-connection=my-private-connection \
            --location=LOCATION

    In the last example, the location is passed with --location. When a flag is
    omitted, the project and the location are taken from gcloud properties
    core/project and compute/region, respectively.

REQUIRED FLAGS
     Private Connection resource - private_connection. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument --private-connection on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --private-connection=PRIVATE_CONNECTION
          ID of the Private Connection or fully qualified identifier for the
          Private Connection.

          To set the private-connection attribute:
          + provide the argument --private-connection on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          The resource name of the location.

          To set the location attribute:
          + provide the argument --private-connection on the command line
            with a fully specified name;
          + provide the argument --location on the command line;
          + set the property compute/region.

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
```

### gcloud vmware private-connections update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PRIVATE_CONNECTION_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires, also in its description; the description of the `update` example names the `compute/region` property (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vmware private-connections update - update a Google Cloud Private
        Connection

SYNOPSIS
    gcloud vmware private-connections update
        (PRIVATE_CONNECTION : --location=LOCATION) [--async]
        [--description=DESCRIPTION] [--routing-mode=ROUTING_MODE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Updates a VMware Engine private connection. Only description and
    routing-mode can be updated.

EXAMPLES
    To update a private connection named PRIVATE_CONNECTION_ID in project
    PROJECT_ID and region us-west1 by changing its description to Updated
    description for the private connection and routing-mode to GLOBAL, run:

        $ gcloud vmware private-connections update PRIVATE_CONNECTION_ID \
            --location=us-west1 --project=PROJECT_ID \
            --description="Updated description for the private connection" \
            --routing-mode=GLOBAL

    Or:

        $ gcloud vmware private-connections update PRIVATE_CONNECTION_ID \
            --description="Updated description for the private connection" \
            --routing-mode=GLOBAL \
            --project=PROJECT_ID \
            --location=LOCATION

    In the second example, the project and the location are passed with
    --project and --location. When a flag is omitted, the project and location
    are taken from gcloud properties core/project and compute/region,
    respectively.

POSITIONAL ARGUMENTS
     Private Connection resource - private_connection. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument private_connection on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       PRIVATE_CONNECTION
          ID of the Private Connection or fully qualified identifier for the
          Private Connection.

          To set the private-connection attribute:
          + provide the argument private_connection on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The resource name of the location.

          To set the location attribute:
          + provide the argument private_connection on the command line with
            a fully specified name;
          + provide the argument --location on the command line;
          + set the property compute/region.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is True. Enabled by default, use --no-async to
        disable.

     --description=DESCRIPTION
        Updated description for this Private Connection.

     --routing-mode=ROUTING_MODE
        Updated routing mode for this Private Connection. ROUTING_MODE must be
        one of: GLOBAL, REGIONAL.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud vmware private-connections create` | `PRIVATE_CONNECTION` | POSITIONAL ARGUMENTS | ID of the Private Connection or fully qualified identifier for the Private Connection. |
| `gcloud vmware private-connections create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The resource name of the location. |
| `gcloud vmware private-connections create` | `--service-project=SERVICE_PROJECT` | REQUIRED FLAGS | Project ID or project number of the service network. |
| `gcloud vmware private-connections create` | `--type=TYPE` | REQUIRED FLAGS | Type of private connection. |
| `gcloud vmware private-connections create` | `--vmware-engine-network=VMWARE_ENGINE_NETWORK` | REQUIRED FLAGS | Resource ID of the legacy VMware Engine network. |
| `gcloud vmware private-connections create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud vmware private-connections create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Text describing the private connection. |
| `gcloud vmware private-connections create` | `--routing-mode=ROUTING_MODE` | OPTIONAL FLAGS | Type of the routing mode. |
| `gcloud vmware private-connections create` | `--service-network=SERVICE_NETWORK` | OPTIONAL FLAGS | Resource ID of the service network to connect with the VMware Engine network to create a private connection. \* For type=PRIVATE\_SERVICE\_ACCESS, this field represents service networking VPC. |
| `gcloud vmware private-connections delete` | `PRIVATE_CONNECTION` | POSITIONAL ARGUMENTS | ID of the Private Connection or fully qualified identifier for the Private Connection. |
| `gcloud vmware private-connections delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The resource name of the location. |
| `gcloud vmware private-connections delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud vmware private-connections describe` | `PRIVATE_CONNECTION` | POSITIONAL ARGUMENTS | ID of the Private Connection or fully qualified identifier for the Private Connection. |
| `gcloud vmware private-connections describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The resource name of the location. |
| `gcloud vmware private-connections list` | `--location=LOCATION` | FLAGS | ID of the regional location or fully qualified identifier for the regional location. |
| `gcloud vmware private-connections list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud vmware private-connections list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud vmware private-connections list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud vmware private-connections list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud vmware private-connections list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud vmware private-connections routes list` | `--private-connection=PRIVATE_CONNECTION` | REQUIRED FLAGS | ID of the Private Connection or fully qualified identifier for the Private Connection. |
| `gcloud vmware private-connections routes list` | `--location=LOCATION` | REQUIRED FLAGS | The resource name of the location. |
| `gcloud vmware private-connections routes list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud vmware private-connections routes list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud vmware private-connections routes list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud vmware private-connections routes list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud vmware private-connections routes list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud vmware private-connections update` | `PRIVATE_CONNECTION` | POSITIONAL ARGUMENTS | ID of the Private Connection or fully qualified identifier for the Private Connection. |
| `gcloud vmware private-connections update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The resource name of the location. |
| `gcloud vmware private-connections update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud vmware private-connections update` | `--description=DESCRIPTION` | FLAGS | Updated description for this Private Connection. |
| `gcloud vmware private-connections update` | `--routing-mode=ROUTING_MODE` | FLAGS | Updated routing mode for this Private Connection. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-30); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-30) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`PRIVATE_CONNECTION_ID`, `SERVICE_NETWORK_ID`), also in their descriptions. Examples that omit the `--location` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Corrected from the official docs: the `--service-network` description of `gcloud vmware private-connections create` in `gcloud help` says "For type=NETAPP_CLOUD_VOLUME", but `--type` has no such choice; its choices are `DELL_POWERSCALE`, `NETAPP_CLOUD_VOLUMES`, `PRIVATE_SERVICE_ACCESS` and `THIRD_PARTY_SERVICE`, and gcloud 593.0.0 rejects `--type=NETAPP_CLOUD_VOLUME` ("argument --type: Invalid choice: 'NETAPP_CLOUD_VOLUME'.") and accepts `--type=NETAPP_CLOUD_VOLUMES`. This page writes `type=NETAPP_CLOUD_VOLUMES` (Adapted).
- Adapted from the official docs: in EXAMPLES, a sentence that says the project or location "is taken from gcloud properties" (or that the location "is taken as global") now first says which of --project / --location the example passes, because the example on this page passes those flags; the original sentence follows verbatim after "When a flag is omitted," and describes the behavior when the flag is not given.
- Corrected from the official docs: the descriptions of the `list` examples that pass `--sort-by=~create_time` say "sorted from oldest to newest", but the `--sort-by` description in the same help says that the default order is ascending and that a field prefixed with `~` is sorted in descending order, so these examples list the newest first. This page changes "oldest to newest" to "newest to oldest" in those descriptions and leaves the examples as they are (Adapted).
- Corrected from the official docs: in EXAMPLES of `update`, `gcloud help` says that the location is taken from the property `compute/regions`, which gcloud does not have; the POSITIONAL ARGUMENTS of the same command name `compute/region`. This page writes `compute/region` (Adapted).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it. Those that omit the `--location` that the SYNOPSIS requires with the short ID (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Corrected from the official docs (read-only examples): read-only examples that name the resource by a short ID omit `--location`, which the SYNOPSIS requires with it (gcloud 593.0.0 otherwise fails with "Error parsing [...]"); the examples here add `--location=LOCATION` and leave the project as the help gives it.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-30). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/vmware/private-connections (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
