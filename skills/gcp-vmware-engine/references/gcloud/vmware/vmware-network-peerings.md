---
source: https://docs.cloud.google.com/sdk/gcloud/reference/vmware/network-peerings
---

# gcloud vmware network-peerings

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud vmware network-peerings create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`VMWARE_ENGINE_NETWORK_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vmware network-peerings create - create a VMware Engine VPC network
        peering

SYNOPSIS
    gcloud vmware network-peerings create
        (NETWORK_PEERING : --location=LOCATION) --peer-network=PEER_NETWORK
        --peer-network-type=PEER_NETWORK_TYPE
        --vmware-engine-network=VMWARE_ENGINE_NETWORK [--async]
        [--description=DESCRIPTION] [--no-exchange-subnet-routes]
        [--no-export-custom-routes] [--no-export-custom-routes-with-public-ip]
        [--no-import-custom-routes] [--no-import-custom-routes-with-public-ip]
        [--peer-mtu=PEER_MTU] [--peer-project=PEER_PROJECT]
        [--vmware-engine-network-project=VMWARE_ENGINE_NETWORK_PROJECT]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a VMware Engine VPC network peering. VPC network peering creation is
    considered finished when the network peering is in ACTIVE state. Check the
    progress of a VPC network peering using gcloud vmware network-peerings
    list.

EXAMPLES
    To create a VPC network peering called new-peering that connects the VMware
    Engine network VMWARE_ENGINE_NETWORK_ID with another VMware Engine network
    another-vmware-engine-network from project another-project, run:

        $ gcloud vmware network-peerings create new-peering \
            --vmware-engine-network=VMWARE_ENGINE_NETWORK_ID \
            --peer-network=another-vmware-engine-network \
            --peer-network-type=VMWARE_ENGINE_NETWORK \
            --peer-project=another-project \
            --project=PROJECT_ID \
            --location=LOCATION

    In this example, the project and the location are passed with --project and
    --location. When a flag is omitted, the project is taken from gcloud
    properties core/project and location is taken as global.

POSITIONAL ARGUMENTS
     VMware Engine VPC network peering resource - network_peering. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument network_peering on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       NETWORK_PEERING
          ID of the VMware Engine VPC network peering or fully qualified
          identifier for the VMware Engine VPC network peering.

          To set the network-peering attribute:
          + provide the argument network_peering on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The resource name of the location.

          To set the location attribute:
          + provide the argument network_peering on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + set location as 'global' (default).

REQUIRED FLAGS
     --peer-network=PEER_NETWORK
        ID of the network to peer with the VMware Engine network. The peer
        network can be a consumer VPC network or another VMware Engine network.

     --peer-network-type=PEER_NETWORK_TYPE
        Type of the VPC network to peer with the VMware Engine network.
        PEER_NETWORK_TYPE must be one of the following:
        * STANDARD: Peering connection used for connecting to another VPC
          network established by the same user. For example, a peering
          connection to another VPC network in the same project or to an
          on-premises network.
        * VMWARE_ENGINE_NETWORK: Peering connection used for connecting to
          another VMware Engine network.
        * PRIVATE_SERVICES_ACCESS: Peering connection used for establishing
          private services access.
        * NETAPP_CLOUD_VOLUMES: Peering connection used for connecting to
          NetApp Cloud Volumes.
        * THIRD_PARTY_SERVICE: Peering connection used for connecting to
          third-party services. Most third-party services require manual setup
          of reverse peering on the VPC network associated with the third-party
          service.
        * DELL_POWERSCALE: Peering connection used for connecting to Dell
          PowerScale Filers.
        * GOOGLE_CLOUD_NETAPP_VOLUMES: Peering connection used for connecting
          to Google Cloud NetApp Volumes. PEER_NETWORK_TYPE must be one of:
          PEER_NETWORK_TYPE_UNSPECIFIED, STANDARD, VMWARE_ENGINE_NETWORK,
          PRIVATE_SERVICES_ACCESS, NETAPP_CLOUD_VOLUMES, THIRD_PARTY_SERVICE,
          DELL_POWERSCALE, GOOGLE_CLOUD_NETAPP_VOLUMES.

     --vmware-engine-network=VMWARE_ENGINE_NETWORK
        ID of the VMware Engine network to attach the new peering to.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is True. Enabled by default, use --no-async to
        disable.

     --description=DESCRIPTION
        User-provided description of the VPC network peering.

     --exchange-subnet-routes
        True if full-mesh connectivity is created and managed automatically
        between peered VPC networks; false otherwise. This field is always true
        because Google Compute Engine automatically creates and manages
        subnetwork routes between two VPC networks when the peering state is
        ACTIVE. Enabled by default, use --no-exchange-subnet-routes to disable.

     --export-custom-routes
        True if custom routes are exported to the peered VPC network; false
        otherwise. The default value is true. Enabled by default, use
        --no-export-custom-routes to disable.

     --export-custom-routes-with-public-ip
        True if all subnet routes with public IP address range are exported;
        false otherwise. The default value is true. Enabled by default, use
        --no-export-custom-routes-with-public-ip to disable.

     --import-custom-routes
        True if custom routes are imported to the peered VPC network; false
        otherwise. The default value is true. Enabled by default, use
        --no-import-custom-routes to disable.

     --import-custom-routes-with-public-ip
        True if all subnet routes with public IP address range are imported;
        false otherwise. The default value is true. Enabled by default, use
        --no-import-custom-routes-with-public-ip to disable.

     --peer-mtu=PEER_MTU
        Maximum transmission unit (MTU) in bytes.

     --peer-project=PEER_PROJECT
        Project ID or project number of the peer network. Use this flag when
        the peer network is in another project.

     --vmware-engine-network-project=VMWARE_ENGINE_NETWORK_PROJECT
        Project of the VMware Engine network to attach the new peering to. Use
        this flag when the VMware Engine network is in another project.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud vmware network-peerings delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NETWORK_PEERING_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vmware network-peerings delete - delete a Google Cloud VMware Engine
        VPC network peering

SYNOPSIS
    gcloud vmware network-peerings delete
        (NETWORK_PEERING : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a VPC network peering. After you delete a VPC network peering, you
    won't be able to access the corresponding VMware Engine network through the
    peer network.

EXAMPLES
    To delete a VPC network peering with name NETWORK_PEERING_ID, run:

        $ gcloud vmware network-peerings delete NETWORK_PEERING_ID \
            --project=PROJECT_ID \
            --location=LOCATION

    In this example, the project and the location are passed with --project and
    --location. When a flag is omitted, the project is taken from gcloud
    properties core/project and location is taken as global.

POSITIONAL ARGUMENTS
     VMware Engine VPC network peering resource - network_peering. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument network_peering on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       NETWORK_PEERING
          ID of the VMware Engine VPC network peering or fully qualified
          identifier for the VMware Engine VPC network peering.

          To set the network-peering attribute:
          + provide the argument network_peering on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The resource name of the location.

          To set the location attribute:
          + provide the argument network_peering on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + set location as 'global' (default).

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

### gcloud vmware network-peerings describe

Adapted (not in the official docs): in this help text, the description of the `describe` example names the --project / --location flags that the example passes (Notes); the `describe` example names the target project with the `PROJECT_ID` placeholder, and adds `--location=LOCATION`, which the SYNOPSIS requires with the short ID, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vmware network-peerings describe - describe a Google Cloud VMware
        Engine VPC network peering

SYNOPSIS
    gcloud vmware network-peerings describe
        (NETWORK_PEERING : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get information about a VPC network peering.

EXAMPLES
    To get information about a VPC network peering called new-peering, run:

        $ gcloud vmware network-peerings describe new-peering \
            --project=PROJECT_ID \
            --location=LOCATION

    In this example, the project and the location are passed with --project and
    --location. When a flag is omitted, the project is taken from gcloud
    properties core/project and location is taken as global.

POSITIONAL ARGUMENTS
     VMware Engine VPC network peering resource - network_peering. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument network_peering on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       NETWORK_PEERING
          ID of the VMware Engine VPC network peering or fully qualified
          identifier for the VMware Engine VPC network peering.

          To set the network-peering attribute:
          + provide the argument network_peering on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The resource name of the location.

          To set the location attribute:
          + provide the argument network_peering on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + set location as 'global' (default).

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud vmware network-peerings list

```text
NAME
    gcloud vmware network-peerings list - list Google Cloud VMware Engine VPC
        network peerings

SYNOPSIS
    gcloud vmware network-peerings list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List VPC network peerings across all locations in your project.

EXAMPLES
    To list all the VPC network peerings created on or after April 12, 2021,
    sorted from oldest to newest, run:

        $ gcloud vmware network-peerings list \
            --filter="createTime > 2021-04-12T00:00:00.00Z" \
            --sort-by=createTime

    In this example, the location is taken as global.

FLAGS
     Location resource - location. This represents a Cloud resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * set location as 'global' (default) with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line;
        * set location as 'global' (default).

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

### gcloud vmware network-peerings routes list

Adapted (not in the official docs): in this help text, the description of the `list` example names the --project / --location flags that the example passes (Notes); the `list` example adds `--location=LOCATION`, which the SYNOPSIS requires with the short ID (the project is left as the help gives it) (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vmware network-peerings routes list - list Google Cloud VMware
        Engine VPC network peering routes

SYNOPSIS
    gcloud vmware network-peerings routes list
        (--network-peering=NETWORK_PEERING : --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List VPC network peering routes across all locations in your project.

EXAMPLES
    To list peering routes imported from peer network via my-peering:

        $ gcloud vmware network-peerings routes list \
            --network-peering=my-peering --filter="direction=INCOMING" \
            --location=LOCATION

    To list peering routes exported to peer network via my-peering:

        $ gcloud vmware network-peerings routes list \
            --network-peering=my-peering --filter="direction=OUTGOING" \
            --location=LOCATION

    In above examples, the location is passed with --location. When a flag is
    omitted, the location is taken as global.

REQUIRED FLAGS
     VMware Engine VPC network peering resource - network_peering. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --network-peering on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --network-peering=NETWORK_PEERING
          ID of the VMware Engine VPC network peering or fully qualified
          identifier for the VMware Engine VPC network peering.

          To set the network-peering attribute:
          + provide the argument --network-peering on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          The resource name of the location.

          To set the location attribute:
          + provide the argument --network-peering on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + set location as 'global' (default).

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

### gcloud vmware network-peerings update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NETWORK_PEERING_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vmware network-peerings update - update a Google Cloud VMware Engine
        VPC network peering

SYNOPSIS
    gcloud vmware network-peerings update
        (NETWORK_PEERING : --location=LOCATION) [--async]
        [--description=DESCRIPTION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a VMware Engine VPC network peering description.

EXAMPLES
    To update only the description of a VPC network peering named NETWORK_PEERING_ID to
    Example description, run:

        $ gcloud vmware network-peerings update NETWORK_PEERING_ID \
            --description="Example description" \
            --project=PROJECT_ID \
            --location=LOCATION

    In this example, the project and the location are passed with --project and
    --location. When a flag is omitted, the project is taken from gcloud
    properties core/project and location is taken as global.

POSITIONAL ARGUMENTS
     VMware Engine VPC network peering resource - network_peering. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument network_peering on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       NETWORK_PEERING
          ID of the VMware Engine VPC network peering or fully qualified
          identifier for the VMware Engine VPC network peering.

          To set the network-peering attribute:
          + provide the argument network_peering on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The resource name of the location.

          To set the location attribute:
          + provide the argument network_peering on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + set location as 'global' (default).

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is True. Enabled by default, use --no-async to
        disable.

     --description=DESCRIPTION
        Updated description for this VPC network peering.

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
| `gcloud vmware network-peerings create` | `NETWORK_PEERING` | POSITIONAL ARGUMENTS | ID of the VMware Engine VPC network peering or fully qualified identifier for the VMware Engine VPC network peering. |
| `gcloud vmware network-peerings create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The resource name of the location. |
| `gcloud vmware network-peerings create` | `--peer-network=PEER_NETWORK` | REQUIRED FLAGS | ID of the network to peer with the VMware Engine network. |
| `gcloud vmware network-peerings create` | `--peer-network-type=PEER_NETWORK_TYPE` | REQUIRED FLAGS | Type of the VPC network to peer with the VMware Engine network. |
| `gcloud vmware network-peerings create` | `--vmware-engine-network=VMWARE_ENGINE_NETWORK` | REQUIRED FLAGS | ID of the VMware Engine network to attach the new peering to. |
| `gcloud vmware network-peerings create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud vmware network-peerings create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | User-provided description of the VPC network peering. |
| `gcloud vmware network-peerings create` | `--exchange-subnet-routes` | OPTIONAL FLAGS | True if full-mesh connectivity is created and managed automatically between peered VPC networks; false otherwise. |
| `gcloud vmware network-peerings create` | `--export-custom-routes` | OPTIONAL FLAGS | True if custom routes are exported to the peered VPC network; false otherwise. |
| `gcloud vmware network-peerings create` | `--export-custom-routes-with-public-ip` | OPTIONAL FLAGS | True if all subnet routes with public IP address range are exported; false otherwise. |
| `gcloud vmware network-peerings create` | `--import-custom-routes` | OPTIONAL FLAGS | True if custom routes are imported to the peered VPC network; false otherwise. |
| `gcloud vmware network-peerings create` | `--import-custom-routes-with-public-ip` | OPTIONAL FLAGS | True if all subnet routes with public IP address range are imported; false otherwise. |
| `gcloud vmware network-peerings create` | `--peer-mtu=PEER_MTU` | OPTIONAL FLAGS | Maximum transmission unit (MTU) in bytes. |
| `gcloud vmware network-peerings create` | `--peer-project=PEER_PROJECT` | OPTIONAL FLAGS | Project ID or project number of the peer network. |
| `gcloud vmware network-peerings create` | `--vmware-engine-network-project=VMWARE_ENGINE_NETWORK_PROJECT` | OPTIONAL FLAGS | Project of the VMware Engine network to attach the new peering to. |
| `gcloud vmware network-peerings delete` | `NETWORK_PEERING` | POSITIONAL ARGUMENTS | ID of the VMware Engine VPC network peering or fully qualified identifier for the VMware Engine VPC network peering. |
| `gcloud vmware network-peerings delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The resource name of the location. |
| `gcloud vmware network-peerings delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud vmware network-peerings describe` | `NETWORK_PEERING` | POSITIONAL ARGUMENTS | ID of the VMware Engine VPC network peering or fully qualified identifier for the VMware Engine VPC network peering. |
| `gcloud vmware network-peerings describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The resource name of the location. |
| `gcloud vmware network-peerings list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud vmware network-peerings list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud vmware network-peerings list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud vmware network-peerings list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud vmware network-peerings list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud vmware network-peerings list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud vmware network-peerings routes list` | `--network-peering=NETWORK_PEERING` | REQUIRED FLAGS | ID of the VMware Engine VPC network peering or fully qualified identifier for the VMware Engine VPC network peering. |
| `gcloud vmware network-peerings routes list` | `--location=LOCATION` | REQUIRED FLAGS | The resource name of the location. |
| `gcloud vmware network-peerings routes list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud vmware network-peerings routes list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud vmware network-peerings routes list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud vmware network-peerings routes list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud vmware network-peerings routes list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud vmware network-peerings update` | `NETWORK_PEERING` | POSITIONAL ARGUMENTS | ID of the VMware Engine VPC network peering or fully qualified identifier for the VMware Engine VPC network peering. |
| `gcloud vmware network-peerings update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The resource name of the location. |
| `gcloud vmware network-peerings update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud vmware network-peerings update` | `--description=DESCRIPTION` | FLAGS | Updated description for this VPC network peering. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-30); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-30) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`NETWORK_PEERING_ID`, `VMWARE_ENGINE_NETWORK_ID`), also in their descriptions. Examples that omit the `--location` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Adapted from the official docs: in EXAMPLES, a sentence that says the project or location "is taken from gcloud properties" (or that the location "is taken as global") now first says which of --project / --location the example passes, because the example on this page passes those flags; the original sentence follows verbatim after "When a flag is omitted," and describes the behavior when the flag is not given.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it. Those that omit the `--location` that the SYNOPSIS requires with the short ID (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Corrected from the official docs (read-only examples): read-only examples that name the resource by a short ID omit `--location`, which the SYNOPSIS requires with it (gcloud 593.0.0 otherwise fails with "Error parsing [...]"); the examples here add `--location=LOCATION` and leave the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-30). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/vmware/network-peerings (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
