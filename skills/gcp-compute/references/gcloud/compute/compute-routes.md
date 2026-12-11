---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/routes
---

# gcloud compute routes

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute routes create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute routes create - create a new route

SYNOPSIS
    gcloud compute routes create NAME --destination-range=DESTINATION_RANGE
        (--next-hop-address=NEXT_HOP_ADDRESS
          | --next-hop-gateway=NEXT_HOP_GATEWAY | --next-hop-ilb=NEXT_HOP_ILB
          | --next-hop-instance=NEXT_HOP_INSTANCE
          | --next-hop-vpn-tunnel=NEXT_HOP_VPN_TUNNEL)
        [--description=DESCRIPTION] [--network=NETWORK; default="default"]
        [--next-hop-ilb-region=NEXT_HOP_ILB_REGION]
        [--next-hop-instance-zone=NEXT_HOP_INSTANCE_ZONE]
        [--next-hop-vpn-tunnel-region=NEXT_HOP_VPN_TUNNEL_REGION]
        [--priority=PRIORITY; default=1000]
        [--resource-manager-tags=[KEY=VALUE,...]] [--tags=TAG,[TAG,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute routes create is used to create routes. A route is a rule
    that specifies how certain packets should be handled by the virtual
    network. Routes are associated with virtual machine instances by tag, and
    the set of routes for a particular VM is called its routing table. For each
    packet leaving a virtual machine, the system searches that machine's
    routing table for a single best matching route.

    Routes match packets by destination IP address, preferring smaller or more
    specific ranges over larger ones (see --destination-range). If there is a
    tie, the system selects the route with the smallest priority value. The
    packet is then forwarded as specified by --next-hop-address,
    --next-hop-instance, --next-hop-vpn-tunnel, or --next-hop-gateway of the
    winning route. Packets that do not match any route in the sending virtual
    machine routing table will be dropped.

    Exactly one of --next-hop-address, --next-hop-gateway,
    --next-hop-vpn-tunnel, or --next-hop-instance must be provided with this
    command.

EXAMPLES
    To create a route with the name 'route-name' with destination range
    '0.0.0.0/0' and with next hop gateway 'default-internet-gateway', run:

        $ gcloud compute routes create route-name \
            --destination-range=0.0.0.0/0 \
            --next-hop-gateway=default-internet-gateway \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the route to create.

REQUIRED FLAGS
     --destination-range=DESTINATION_RANGE
        The destination range of outgoing packets that the route will apply to.
        To match all traffic, use ``0.0.0.0/0''.

     Exactly one of these must be specified:

       --next-hop-address=NEXT_HOP_ADDRESS
          Specifies the IP address of an instance that should handle matching
          packets. The instance must have IP forwarding enabled (i.e., include
          --can-ip-forward when creating the instance using gcloud compute
          instances create)

       --next-hop-gateway=NEXT_HOP_GATEWAY
          Specifies the gateway that should handle matching packets. Currently,
          the only acceptable value is default-internet-gateway which is a
          gateway operated by Google Compute Engine.

       --next-hop-ilb=NEXT_HOP_ILB
          Specifies the name or IP address of a forwarding rule for an internal
          TCP/UDP load balancer. The forwarding rule's --load-balancing-scheme
          must be INTERNAL. You can use any --destination-range that doesn't
          exactly match the destination of a subnet route and isn't more
          specific (has a longer subnet mask) than the destination of a subnet
          route. For more information, see
          https://cloud.google.com/load-balancing/docs/internal/ilb-next-hop-overview#destination_range.

       --next-hop-instance=NEXT_HOP_INSTANCE
          Specifies the name of an instance that should handle traffic matching
          this route. When this flag is specified, the zone of the instance
          must be specified using --next-hop-instance-zone.

       --next-hop-vpn-tunnel=NEXT_HOP_VPN_TUNNEL
          The target VPN tunnel that will receive forwarded traffic.

OPTIONAL FLAGS
     --description=DESCRIPTION
        An optional, textual description for the route.

     --network=NETWORK; default="default"
        Specifies the network to which the route will be applied.

     --next-hop-ilb-region=NEXT_HOP_ILB_REGION
        The region of the next hop forwarding rule. If not specified, you might
        be prompted to select a region (interactive mode only).

        To avoid prompting when this flag is omitted, you can set the
        compute/region property:

            $ gcloud config set compute/region REGION

        A list of regions can be fetched by running:

            $ gcloud compute regions list

        To unset the property, run:

            $ gcloud config unset compute/region

        Alternatively, the region can be stored in the environment variable
        CLOUDSDK_COMPUTE_REGION.

     --next-hop-instance-zone=NEXT_HOP_INSTANCE_ZONE
        The zone of the next hop instance. If not specified, you might be
        prompted to select a zone (interactive mode only). gcloud attempts to
        identify the appropriate zone by searching for resources in your
        currently active project. If the zone cannot be determined, gcloud
        prompts you for a selection with all available Google Cloud Platform
        zones.

        To avoid prompting when this flag is omitted, the user can set the
        compute/zone property:

            $ gcloud config set compute/zone ZONE

        A list of zones can be fetched by running:

            $ gcloud compute zones list

        To unset the property, run:

            $ gcloud config unset compute/zone

        Alternatively, the zone can be stored in the environment variable
        CLOUDSDK_COMPUTE_ZONE.

     --next-hop-vpn-tunnel-region=NEXT_HOP_VPN_TUNNEL_REGION
        The region of the next hop vpn tunnel. If not specified, you might be
        prompted to select a region (interactive mode only).

        To avoid prompting when this flag is omitted, you can set the
        compute/region property:

            $ gcloud config set compute/region REGION

        A list of regions can be fetched by running:

            $ gcloud compute regions list

        To unset the property, run:

            $ gcloud config unset compute/region

        Alternatively, the region can be stored in the environment variable
        CLOUDSDK_COMPUTE_REGION.

     --priority=PRIORITY; default=1000
        Specifies the priority of this route relative to other routes with the
        same specificity. The lower the value, the higher the priority.

     --resource-manager-tags=[KEY=VALUE,...]
        A comma-separated list of Resource Manager tags to apply to the route.

     --tags=TAG,[TAG,...]
        Identifies the set of instances that this route will apply to. If no
        tags are provided, the route will apply to all instances in the
        network.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute routes create

        $ gcloud beta compute routes create
```

### gcloud compute routes delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute routes delete - delete routes

SYNOPSIS
    gcloud compute routes delete NAME [NAME ...] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute routes delete deletes one or more Compute Engine routes.

EXAMPLES
    To delete a route with the name 'route-name', run:

        $ gcloud compute routes delete route-name \
            --project=PROJECT_ID

    To delete two routes with the names 'route-name1' and 'route-name2', run:

        $ gcloud compute routes delete route-name1 route-name2 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME [NAME ...]
        Names of the routes to delete.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute routes delete

        $ gcloud beta compute routes delete
```

### gcloud compute routes describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute routes describe - describe a route

SYNOPSIS
    gcloud compute routes describe NAME [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute routes describe displays all data associated with a Compute
    Engine route in a project.

EXAMPLES
    To describe a route with the name 'route-name', run:

        $ gcloud compute routes describe route-name \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the route to describe.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute routes describe

        $ gcloud beta compute routes describe
```

### gcloud compute routes list

```text
NAME
    gcloud compute routes list - list non-dynamic Google Compute Engine routes

SYNOPSIS
    gcloud compute routes list [NAME ...] [--regexp=REGEXP, -r REGEXP]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute routes list displays all custom static, subnet, and peering
    routes in VPC networks in a project.

    To list custom dynamic routes learned by Cloud Routers, query the status of
    the Cloud Router that learned the route using gcloud compute routers
    get-status. For more details, refer to
    https://cloud.google.com/vpc/docs/using-routes#listingroutes.

EXAMPLES
    To list all non-dynamic routes in a project in table form, run:

        $ gcloud compute routes list

    To list the URIs of all non-dynamic routes in a project, run:

        $ gcloud compute routes list --uri

POSITIONAL ARGUMENTS
     [NAME ...]
        (DEPRECATED) If provided, show details for the specified names and/or
        URIs of resources.

        Argument NAME is deprecated. Use --filter="name=( 'NAME' ... )"
        instead.

FLAGS
     --regexp=REGEXP, -r REGEXP
        (DEPRECATED) Regular expression to filter the names of the results on.
        Any names that do not match the entire regular expression will be
        filtered out.

        Flag --regexp is deprecated. Use --filter="name~'REGEXP'" instead.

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

        $ gcloud alpha compute routes list

        $ gcloud beta compute routes list
```

### gcloud beta compute routes create

```text
NAME
    gcloud beta compute routes create - create a new route

SYNOPSIS
    gcloud beta compute routes create NAME
        --destination-range=DESTINATION_RANGE
        (--next-hop-address=NEXT_HOP_ADDRESS
          | --next-hop-gateway=NEXT_HOP_GATEWAY | --next-hop-ilb=NEXT_HOP_ILB
          | --next-hop-instance=NEXT_HOP_INSTANCE
          | --next-hop-vpn-tunnel=NEXT_HOP_VPN_TUNNEL)
        [--description=DESCRIPTION] [--network=NETWORK; default="default"]
        [--next-hop-ilb-region=NEXT_HOP_ILB_REGION]
        [--next-hop-instance-zone=NEXT_HOP_INSTANCE_ZONE]
        [--next-hop-vpn-tunnel-region=NEXT_HOP_VPN_TUNNEL_REGION]
        [--priority=PRIORITY; default=1000]
        [--resource-manager-tags=[KEY=VALUE,...]] [--tags=TAG,[TAG,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute routes delete

```text
NAME
    gcloud beta compute routes delete - delete routes

SYNOPSIS
    gcloud beta compute routes delete NAME [NAME ...] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute routes describe

```text
NAME
    gcloud beta compute routes describe - describe a route

SYNOPSIS
    gcloud beta compute routes describe NAME [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute routes list

```text
NAME
    gcloud beta compute routes list - list non-dynamic Google Compute Engine
        routes

SYNOPSIS
    gcloud beta compute routes list [NAME ...] [--regexp=REGEXP, -r REGEXP]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute routes create

```text
NAME
    gcloud alpha compute routes create - create a new route

SYNOPSIS
    gcloud alpha compute routes create NAME
        --destination-range=DESTINATION_RANGE
        (--next-hop-address=NEXT_HOP_ADDRESS
          | --next-hop-gateway=NEXT_HOP_GATEWAY | --next-hop-ilb=NEXT_HOP_ILB
          | --next-hop-instance=NEXT_HOP_INSTANCE
          | --next-hop-vpn-tunnel=NEXT_HOP_VPN_TUNNEL)
        [--description=DESCRIPTION] [--network=NETWORK; default="default"]
        [--next-hop-ilb-region=NEXT_HOP_ILB_REGION]
        [--next-hop-instance-zone=NEXT_HOP_INSTANCE_ZONE]
        [--next-hop-vpn-tunnel-region=NEXT_HOP_VPN_TUNNEL_REGION]
        [--priority=PRIORITY; default=1000]
        [--resource-manager-tags=[KEY=VALUE,...]] [--tags=TAG,[TAG,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute routes delete

```text
NAME
    gcloud alpha compute routes delete - delete routes

SYNOPSIS
    gcloud alpha compute routes delete NAME [NAME ...] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute routes describe

```text
NAME
    gcloud alpha compute routes describe - describe a route

SYNOPSIS
    gcloud alpha compute routes describe NAME [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute routes list

```text
NAME
    gcloud alpha compute routes list - list non-dynamic Google Compute Engine
        routes

SYNOPSIS
    gcloud alpha compute routes list [NAME ...] [--regexp=REGEXP, -r REGEXP]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute routes test-iam-permissions

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha compute routes test-iam-permissions - test IAM permissions for
        a Compute Engine route

SYNOPSIS
    gcloud alpha compute routes test-iam-permissions ROUTE
        --permissions=[PERMISSIONS,...] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To test if the caller has 'compute.routes.get' permission on a route, run:

        $ gcloud alpha compute routes test-iam-permissions my-route \
            --permissions=compute.routes.get \
            --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute routes create` | `NAME` | POSITIONAL ARGUMENTS | Name of the route to create. |
| `gcloud compute routes create` | `--destination-range=DESTINATION_RANGE` | REQUIRED FLAGS | The destination range of outgoing packets that the route will apply to. |
| `gcloud compute routes create` | `--next-hop-address=NEXT_HOP_ADDRESS` | REQUIRED FLAGS | Specifies the IP address of an instance that should handle matching packets. |
| `gcloud compute routes create` | `--next-hop-gateway=NEXT_HOP_GATEWAY` | REQUIRED FLAGS | Specifies the gateway that should handle matching packets. |
| `gcloud compute routes create` | `--next-hop-ilb=NEXT_HOP_ILB` | REQUIRED FLAGS | Specifies the name or IP address of a forwarding rule for an internal TCP/UDP load balancer. |
| `gcloud compute routes create` | `--next-hop-instance=NEXT_HOP_INSTANCE` | REQUIRED FLAGS | Specifies the name of an instance that should handle traffic matching this route. |
| `gcloud compute routes create` | `--next-hop-vpn-tunnel=NEXT_HOP_VPN_TUNNEL` | REQUIRED FLAGS | The target VPN tunnel that will receive forwarded traffic. |
| `gcloud compute routes create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | An optional, textual description for the route. |
| `gcloud compute routes create` | `--network=NETWORK` | OPTIONAL FLAGS | Specifies the network to which the route will be applied. Default: "default". |
| `gcloud compute routes create` | `--next-hop-ilb-region=NEXT_HOP_ILB_REGION` | OPTIONAL FLAGS | The region of the next hop forwarding rule. |
| `gcloud compute routes create` | `--next-hop-instance-zone=NEXT_HOP_INSTANCE_ZONE` | OPTIONAL FLAGS | The zone of the next hop instance. |
| `gcloud compute routes create` | `--next-hop-vpn-tunnel-region=NEXT_HOP_VPN_TUNNEL_REGION` | OPTIONAL FLAGS | The region of the next hop vpn tunnel. |
| `gcloud compute routes create` | `--priority=PRIORITY` | OPTIONAL FLAGS | Specifies the priority of this route relative to other routes with the same specificity. Default: 1000. |
| `gcloud compute routes create` | `--resource-manager-tags=[KEY=VALUE,...]` | OPTIONAL FLAGS | A comma-separated list of Resource Manager tags to apply to the route. |
| `gcloud compute routes create` | `--tags=TAG,[TAG,...]` | OPTIONAL FLAGS | Identifies the set of instances that this route will apply to. |
| `gcloud compute routes delete` | `NAME [NAME ...]` | POSITIONAL ARGUMENTS | Names of the routes to delete. |
| `gcloud compute routes describe` | `NAME` | POSITIONAL ARGUMENTS | Name of the route to describe. |
| `gcloud compute routes list` | `[NAME ...]` | POSITIONAL ARGUMENTS | (DEPRECATED) If provided, show details for the specified names and/or URIs of resources. |
| `gcloud compute routes list` | `--regexp=REGEXP, -r REGEXP` | FLAGS | (DEPRECATED) Regular expression to filter the names of the results on. |
| `gcloud compute routes list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute routes list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compute routes list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute routes list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compute routes list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha compute routes test-iam-permissions` | `ROUTE` | POSITIONAL ARGUMENTS | ID of the route or fully qualified identifier for the route. |
| `gcloud alpha compute routes test-iam-permissions` | `--permissions=[PERMISSIONS,...]` | REQUIRED FLAGS | Permissions to be tested. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (IAM policy examples): the `test-iam-permissions` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Deprecated (quoted from the 593.0.0 help; the migration target is the one the help names): `gcloud compute routes list NAME`: "Argument NAME is deprecated. Use --filter="name=( 'NAME' ... )" instead."; `gcloud compute routes list --regexp`: "Flag --regexp is deprecated. Use --filter="name~'REGEXP'" instead.".
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/routes (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
