---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/routers/update-bgp-peer
---

# gcloud compute routers update-bgp-peer

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute routers update-bgp-peer

Adapted (not in the official docs): in this help text, the `update-bgp-peer` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAME_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute routers update-bgp-peer - update a BGP peer on a Compute
        Engine router

SYNOPSIS
    gcloud compute routers update-bgp-peer NAME --peer-name=PEER_NAME
        [--advertised-route-priority=ADVERTISED_ROUTE_PRIORITY]
        [--advertisement-mode=MODE] [--async] [--clear-md5-authentication-key]
        [--custom-learned-route-priority=PRIORITY] [--[no-]enable-ipv4]
        [--[no-]enable-ipv6] [--[no-]enabled]
        [--export-policies=[EXPORT_POLICY,...]]
        [--import-policies=[IMPORT_POLICY,...]] [--interface=INTERFACE]
        [--ip-address=IP_ADDRESS] [--ipv4-nexthop-address=IPV4_NEXTHOP_ADDRESS]
        [--ipv6-nexthop-address=IPV6_NEXTHOP_ADDRESS]
        [--md5-authentication-key=MD5_AUTHENTICATION_KEY] [--peer-asn=PEER_ASN]
        [--peer-ip-address=PEER_IP_ADDRESS]
        [--peer-ipv4-nexthop-address=PEER_IPV4_NEXTHOP_ADDRESS]
        [--peer-ipv6-nexthop-address=PEER_IPV6_NEXTHOP_ADDRESS]
        [--region=REGION] [--set-advertisement-groups=[GROUP,...]]
        [--set-advertisement-ranges=[CIDR_RANGE=DESC,...]]
        [--set-custom-learned-route-ranges=[CIDR_RANGE,...]]
        [--add-advertisement-groups=[GROUP,...]
          | --add-advertisement-ranges=[CIDR_RANGE=DESC,...]
          | --remove-advertisement-groups=[GROUP,...]
          | --remove-advertisement-ranges=[CIDR_RANGE,...]]
        [--add-custom-learned-route-ranges=[CIDR_RANGE,...]
          | --remove-custom-learned-route-ranges=[CIDR_RANGE,...]]
        [--bfd-min-receive-interval=BFD_MIN_RECEIVE_INTERVAL
          --bfd-min-transmit-interval=BFD_MIN_TRANSMIT_INTERVAL
          --bfd-multiplier=BFD_MULTIPLIER
          --bfd-session-initialization-mode=BFD_SESSION_INITIALIZATION_MODE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute routers update-bgp-peer is used to update a BGP peer on a
    Compute Engine router.

EXAMPLES
    To update a BGP peer named my-bgp-peer on a router named NAME_ID in
    region us-central1 to advertise the custom IP range 192.168.20.0/24, run:

        $ gcloud compute routers update-bgp-peer NAME_ID \
            --peer-name=my-bgp-peer --region=us-central1 \
            --advertisement-mode=CUSTOM \
            --set-advertisement-ranges=192.168.20.0/24=peer-subnet \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the router to operate on.

REQUIRED FLAGS
     --peer-name=PEER_NAME
        The name of the new BGP peer being updated.

OPTIONAL FLAGS
     --advertised-route-priority=ADVERTISED_ROUTE_PRIORITY
        The priority of routes advertised to this BGP peer. In the case where
        there is more than one matching route of maximum length, the routes
        with lowest priority value win. 0 <= priority <= 65535. If not
        specified, will use Google-managed priorities.

     --advertisement-mode=MODE
        The BGP advertisement mode for this peer, which determines how routes
        are advertised.

        MODE must be one of:

         CUSTOM
            Custom (user-configured) BGP advertisement mode, which overrides
            the parent Cloud Router's advertisement configuration and
            advertises only explicitly defined route prefixes or subnet groups
            (does not affect NCC transit dynamic routes).
         DEFAULT
            Default BGP advertisement mode, which inherits the advertisement
            configuration of the parent Cloud Router (advertises eligible VPC
            subnet routes if the router uses DEFAULT mode, or the router's
            custom routes if the router uses CUSTOM mode).

     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --clear-md5-authentication-key
        If specified, remove MD5 authentication from the BGP peer.

     --custom-learned-route-priority=PRIORITY
        Routing priority assigned to all manually configured custom learned
        route IP address ranges for this BGP peer. This value must be an
        integer between 0 and 65535, inclusive. Routes with the lowest priority
        value are preferred during route selection. If omitted when adding a
        peer, defaults to 100; when updating a peer, the existing priority is
        preserved.

     --[no-]enable-ipv4
        If IPv4 is enabled, the peer connection can be established with IPv4
        route exchange. If disabled, no IPv4 route exchange is allowed on any
        active session. Use --enable-ipv4 to enable and --no-enable-ipv4 to
        disable.

     --[no-]enable-ipv6
        If IPv6 is enabled, the peer connection can be established with IPv6
        route exchange. If disabled, no IPv6 route exchange is allowed on any
        active session. Use --enable-ipv6 to enable and --no-enable-ipv6 to
        disable.

     --[no-]enabled
        If enabled, the peer connection can be established with routing
        information. If disabled, any active session with the peer is
        terminated and all associated routing information is removed. Use
        --enabled to enable and --no-enabled to disable.

     --export-policies=[EXPORT_POLICY,...]
        Comma-separated list of export policies. Passing an empty string
        removes all export policies.

     --import-policies=[IMPORT_POLICY,...]
        Comma-separated list of import policies. Passing an empty string
        removes all import policies.

     --interface=INTERFACE
        The name of the interface for this BGP peer.

     --ip-address=IP_ADDRESS
        The address of the Cloud Router interface for this BGP peer. Must be a
        link-local IPv4 address in the range 169.254.0.0/16 or an ULA IPv6
        address in the range fdff:1::/64. It must also be in the same subnet as
        the interface address of the peer router.

     --ipv4-nexthop-address=IPV4_NEXTHOP_ADDRESS
        If IPv4 route exchange is enabled for IPv6-based BGP, the IPv4 next hop
        address of the Cloud Router interface for this BGP peer. Ignored
        otherwise. Must be a Google owned link-local IPv4 address in the range
        169.254.0.0/16 and must belong to the same subnet as the interface
        address of the peer router.

     --ipv6-nexthop-address=IPV6_NEXTHOP_ADDRESS
        If IPv6 route exchange is enabled for IPv4-based BGP, the IPv6 next hop
        address of the Cloud Router interface for this BGP peer. Ignored
        otherwise. Must be a Google owned global unicast IPv6 address belonging
        to the range 2600:2d00:0:2:0:0:0:0/64 or 2600:2d00:0:3:0:0:0:0/64 and
        must belong to same subnet as the interface address of the peer router.

     --md5-authentication-key=MD5_AUTHENTICATION_KEY
        The MD5 authentication key for this BGP peer. Maximum length is 80
        characters. Can contain only printable ASCII characters.

     --peer-asn=PEER_ASN
        The BGP autonomous system number (ASN) for this BGP peer. Must be a
        16-bit or 32-bit private ASN as defined in
        https://tools.ietf.org/html/rfc6996, for example --asn=64512.

     --peer-ip-address=PEER_IP_ADDRESS
        The address of the peer router. Must be a link-local IPv4 address in
        the range 169.254.0.0/16 or an ULA IPv6 address in the range
        fdff:1::/64.

     --peer-ipv4-nexthop-address=PEER_IPV4_NEXTHOP_ADDRESS
        If IPv4 route exchange is enabled for IPv6-based BGP, the IPv4 next hop
        address of the peer router. Ignored otherwise. Must be a Google owned
        link-local IPv4 address in the range 169.254.0.0/16.

     --peer-ipv6-nexthop-address=PEER_IPV6_NEXTHOP_ADDRESS
        If IPv6 route exchange is enabled for IPv4-based BGP, the IPv6 next hop
        address of the peer router. Ignored otherwise. Must be a Google owned
        global unicast IPv6 address belonging to the range
        2600:2d00:0:2:0:0:0:0/64 or 2600:2d00:0:3:0:0:0:0/64.

     --region=REGION
        Region of the router to operate on. If not specified, you might be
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

     --set-advertisement-groups=[GROUP,...]
        Comma-separated list of predefined groups of IP ranges to dynamically
        advertise on this peer, replacing any previously configured groups.
        This flag can only be specified when operating in custom advertisement
        mode (or when setting --advertisement-mode=CUSTOM).

        GROUP must be (only one value is supported):

         ALL_SUBNETS
            Automatically advertise all available subnets. This excludes any
            routes learned for subnets that use VPC Network Peering.

     --set-advertisement-ranges=[CIDR_RANGE=DESC,...]
        Comma-separated list of individual IP ranges, in CIDR format, to
        dynamically advertise on this peer. Each IP range can optionally
        include a text description DESC delimited by an equals sign (for
        example, --set-advertisement-ranges=192.168.10.0/24 or
        --set-advertisement-ranges=192.168.10.0/24=my-networks). Replaces
        existing custom advertisement ranges on this peer. This flag can only
        be specified when operating in custom advertisement mode (enabled with
        --advertisement-mode=CUSTOM).

     --set-custom-learned-route-ranges=[CIDR_RANGE,...]
        Comma-separated list of user-defined custom learned route IP address
        ranges for this BGP peer (for example,
        192.0.2.1,198.51.100.0/24,2001:db8:abcd:12::/64), replacing any
        existing custom learned route ranges. Each entry must be a valid IPv4
        or IPv6 CIDR-formatted prefix. If an IP address is provided without a
        subnet mask, it is interpreted as a /32 singular IP address range for
        IPv4, and /128 for IPv6.

     At most one of these can be specified:

       --add-advertisement-groups=[GROUP,...]
          Comma-separated list of predefined groups of IP ranges to dynamically
          advertise on this peer. This list is appended to any existing
          advertisements. This flag can only be specified when the peer is
          operating in custom advertisement mode.

          GROUP must be (only one value is supported):

           ALL_SUBNETS
              Automatically advertise all available subnets. This excludes any
              routes learned for subnets that use VPC Network Peering.

       --add-advertisement-ranges=[CIDR_RANGE=DESC,...]
          Comma-separated list of individual IP ranges, in CIDR format, to
          dynamically advertise on this peer. This list is appended to any
          existing advertisements. Each IP range can optionally include a text
          description DESC delimited by an equals sign (for example,
          192.168.10.0/24 or 192.168.10.0/24=my-networks). This flag can only
          be specified when the peer is operating in custom advertisement mode.

       --remove-advertisement-groups=[GROUP,...]
          Comma-separated list of predefined groups of IP ranges to remove from
          dynamic advertisement on this peer. Each group in the list must
          already exist in the current set of custom advertisements. This flag
          can only be specified when the peer is operating in custom
          advertisement mode.

          GROUP must be (only one value is supported):

           ALL_SUBNETS
              Automatically advertise all available subnets. This excludes any
              routes learned for subnets that use VPC Network Peering.

       --remove-advertisement-ranges=[CIDR_RANGE,...]
          Comma-separated list of individual IP ranges, in CIDR format, to
          remove from dynamic advertisement on this peer (for example,
          192.168.0.0/16,10.0.2.0/24). Each IP range must match an existing
          advertised CIDR range (do not include descriptions). This flag can
          only be specified when the peer is operating in custom advertisement
          mode.

     At most one of these can be specified:

       --add-custom-learned-route-ranges=[CIDR_RANGE,...]
          Comma-separated list of user-defined IP address ranges to append to
          this BGP peer as custom learned routes (for example,
          192.0.2.1,198.51.100.0/24,2001:db8:abcd:12::/64). These static ranges
          simulate routing prefixes being dynamically advertised by the peer.
          Each entry must be a valid IPv4 or IPv6 CIDR-formatted prefix. If an
          IP address is provided without a subnet mask, it is interpreted as a
          /32 singular IP address range for IPv4, and /128 for IPv6.

       --remove-custom-learned-route-ranges=[CIDR_RANGE,...]
          Comma-separated list of user-defined custom learned route IP address
          ranges to remove from this BGP peer (for example,
          192.0.2.1,198.51.100.0/24,2001:db8:abcd:12::/64). Each entry in the
          list must be a valid IPv4 or IPv6 CIDR-formatted prefix and must
          match an existing custom learned route configured on the peer. If an
          IP address is provided without a subnet mask, it is interpreted as a
          /32 singular IP address range for IPv4, and /128 for IPv6.

     Arguments to update BFD (Bidirectional Forwarding Detection) settings:

     --bfd-min-receive-interval=BFD_MIN_RECEIVE_INTERVAL
        The minimum receive interval between BFD control packets. The default
        is 1000 milliseconds. See $ gcloud topic datetimes for information on
        duration formats.

     --bfd-min-transmit-interval=BFD_MIN_TRANSMIT_INTERVAL
        The minimum transmit interval between BFD control packets. The default
        is 1000 milliseconds. See $ gcloud topic datetimes for information on
        duration formats.

     --bfd-multiplier=BFD_MULTIPLIER
        The number of consecutive BFD control packets that must be missed
        before BFD declares that a peer is unavailable.

     --bfd-session-initialization-mode=BFD_SESSION_INITIALIZATION_MODE
        The BFD session initialization mode for this BGP peer. Must be one of:

        ACTIVE - The Cloud Router will initiate the BFD session for this BGP
        peer.

        PASSIVE - The Cloud Router will wait for the peer router to initiate
        the BFD session for this BGP peer.

        DISABLED - BFD is disabled for this BGP peer.

        BFD_SESSION_INITIALIZATION_MODE must be one of:

         ACTIVE
            The Cloud Router will initiate the BFD session for this BGP peer.
         DISABLED
            BFD is disabled for this BGP peer.
         PASSIVE
            The Cloud Router will wait for the peer router to initiate the BFD
            session for this BGP peer.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute routers update-bgp-peer

        $ gcloud beta compute routers update-bgp-peer
```

### gcloud beta compute routers update-bgp-peer

```text
NAME
    gcloud beta compute routers update-bgp-peer - update a BGP peer on a
        Compute Engine router

SYNOPSIS
    gcloud beta compute routers update-bgp-peer NAME --peer-name=PEER_NAME
        [--advertised-route-priority=ADVERTISED_ROUTE_PRIORITY]
        [--advertisement-mode=MODE] [--async] [--clear-md5-authentication-key]
        [--custom-learned-route-priority=PRIORITY] [--[no-]enable-ipv4]
        [--[no-]enable-ipv6] [--[no-]enabled]
        [--export-policies=[EXPORT_POLICY,...]]
        [--import-policies=[IMPORT_POLICY,...]] [--interface=INTERFACE]
        [--ip-address=IP_ADDRESS] [--ipv4-nexthop-address=IPV4_NEXTHOP_ADDRESS]
        [--ipv6-nexthop-address=IPV6_NEXTHOP_ADDRESS]
        [--md5-authentication-key=MD5_AUTHENTICATION_KEY] [--peer-asn=PEER_ASN]
        [--peer-ip-address=PEER_IP_ADDRESS]
        [--peer-ipv4-nexthop-address=PEER_IPV4_NEXTHOP_ADDRESS]
        [--peer-ipv6-nexthop-address=PEER_IPV6_NEXTHOP_ADDRESS]
        [--region=REGION] [--set-advertisement-groups=[GROUP,...]]
        [--set-advertisement-ranges=[CIDR_RANGE=DESC,...]]
        [--set-custom-learned-route-ranges=[CIDR_RANGE,...]]
        [--add-advertisement-groups=[GROUP,...]
          | --add-advertisement-ranges=[CIDR_RANGE=DESC,...]
          | --remove-advertisement-groups=[GROUP,...]
          | --remove-advertisement-ranges=[CIDR_RANGE,...]]
        [--add-custom-learned-route-ranges=[CIDR_RANGE,...]
          | --remove-custom-learned-route-ranges=[CIDR_RANGE,...]]
        [--bfd-min-receive-interval=BFD_MIN_RECEIVE_INTERVAL
          --bfd-min-transmit-interval=BFD_MIN_TRANSMIT_INTERVAL
          --bfd-multiplier=BFD_MULTIPLIER
          --bfd-session-initialization-mode=BFD_SESSION_INITIALIZATION_MODE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute routers update-bgp-peer

```text
NAME
    gcloud alpha compute routers update-bgp-peer - update a BGP peer on a
        Compute Engine router

SYNOPSIS
    gcloud alpha compute routers update-bgp-peer NAME --peer-name=PEER_NAME
        [--advertised-route-priority=ADVERTISED_ROUTE_PRIORITY]
        [--advertisement-mode=MODE] [--async] [--clear-md5-authentication-key]
        [--custom-learned-route-priority=PRIORITY] [--[no-]enable-ipv4]
        [--[no-]enable-ipv6] [--[no-]enabled]
        [--export-policies=[EXPORT_POLICY,...]]
        [--import-policies=[IMPORT_POLICY,...]] [--interface=INTERFACE]
        [--ip-address=IP_ADDRESS] [--ipv4-nexthop-address=IPV4_NEXTHOP_ADDRESS]
        [--ipv6-nexthop-address=IPV6_NEXTHOP_ADDRESS]
        [--md5-authentication-key=MD5_AUTHENTICATION_KEY] [--peer-asn=PEER_ASN]
        [--peer-ip-address=PEER_IP_ADDRESS]
        [--peer-ipv4-nexthop-address=PEER_IPV4_NEXTHOP_ADDRESS]
        [--peer-ipv6-nexthop-address=PEER_IPV6_NEXTHOP_ADDRESS]
        [--region=REGION] [--set-advertisement-groups=[GROUP,...]]
        [--set-advertisement-ranges=[CIDR_RANGE=DESC,...]]
        [--set-custom-learned-route-ranges=[CIDR_RANGE,...]]
        [--add-advertisement-groups=[GROUP,...]
          | --add-advertisement-ranges=[CIDR_RANGE=DESC,...]
          | --remove-advertisement-groups=[GROUP,...]
          | --remove-advertisement-ranges=[CIDR_RANGE,...]]
        [--add-custom-learned-route-ranges=[CIDR_RANGE,...]
          | --remove-custom-learned-route-ranges=[CIDR_RANGE,...]]
        [--bfd-min-receive-interval=BFD_MIN_RECEIVE_INTERVAL
          --bfd-min-transmit-interval=BFD_MIN_TRANSMIT_INTERVAL
          --bfd-multiplier=BFD_MULTIPLIER
          --bfd-session-initialization-mode=BFD_SESSION_INITIALIZATION_MODE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute routers update-bgp-peer` | `NAME` | POSITIONAL ARGUMENTS | Name of the router to operate on. |
| `gcloud compute routers update-bgp-peer` | `--peer-name=PEER_NAME` | REQUIRED FLAGS | The name of the new BGP peer being updated. |
| `gcloud compute routers update-bgp-peer` | `--advertised-route-priority=ADVERTISED_ROUTE_PRIORITY` | OPTIONAL FLAGS | The priority of routes advertised to this BGP peer. |
| `gcloud compute routers update-bgp-peer` | `--advertisement-mode=MODE` | OPTIONAL FLAGS | The BGP advertisement mode for this peer, which determines how routes are advertised. |
| `gcloud compute routers update-bgp-peer` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud compute routers update-bgp-peer` | `--clear-md5-authentication-key` | OPTIONAL FLAGS | If specified, remove MD5 authentication from the BGP peer. |
| `gcloud compute routers update-bgp-peer` | `--custom-learned-route-priority=PRIORITY` | OPTIONAL FLAGS | Routing priority assigned to all manually configured custom learned route IP address ranges for this BGP peer. |
| `gcloud compute routers update-bgp-peer` | `--[no-]enable-ipv4` | OPTIONAL FLAGS | If IPv4 is enabled, the peer connection can be established with IPv4 route exchange. |
| `gcloud compute routers update-bgp-peer` | `--[no-]enable-ipv6` | OPTIONAL FLAGS | If IPv6 is enabled, the peer connection can be established with IPv6 route exchange. |
| `gcloud compute routers update-bgp-peer` | `--[no-]enabled` | OPTIONAL FLAGS | If enabled, the peer connection can be established with routing information. |
| `gcloud compute routers update-bgp-peer` | `--export-policies=[EXPORT_POLICY,...]` | OPTIONAL FLAGS | Comma-separated list of export policies. |
| `gcloud compute routers update-bgp-peer` | `--import-policies=[IMPORT_POLICY,...]` | OPTIONAL FLAGS | Comma-separated list of import policies. |
| `gcloud compute routers update-bgp-peer` | `--interface=INTERFACE` | OPTIONAL FLAGS | The name of the interface for this BGP peer. |
| `gcloud compute routers update-bgp-peer` | `--ip-address=IP_ADDRESS` | OPTIONAL FLAGS | The address of the Cloud Router interface for this BGP peer. |
| `gcloud compute routers update-bgp-peer` | `--ipv4-nexthop-address=IPV4_NEXTHOP_ADDRESS` | OPTIONAL FLAGS | If IPv4 route exchange is enabled for IPv6-based BGP, the IPv4 next hop address of the Cloud Router interface for this BGP peer. |
| `gcloud compute routers update-bgp-peer` | `--ipv6-nexthop-address=IPV6_NEXTHOP_ADDRESS` | OPTIONAL FLAGS | If IPv6 route exchange is enabled for IPv4-based BGP, the IPv6 next hop address of the Cloud Router interface for this BGP peer. |
| `gcloud compute routers update-bgp-peer` | `--md5-authentication-key=MD5_AUTHENTICATION_KEY` | OPTIONAL FLAGS | The MD5 authentication key for this BGP peer. |
| `gcloud compute routers update-bgp-peer` | `--peer-asn=PEER_ASN` | OPTIONAL FLAGS | The BGP autonomous system number (ASN) for this BGP peer. |
| `gcloud compute routers update-bgp-peer` | `--peer-ip-address=PEER_IP_ADDRESS` | OPTIONAL FLAGS | The address of the peer router. |
| `gcloud compute routers update-bgp-peer` | `--peer-ipv4-nexthop-address=PEER_IPV4_NEXTHOP_ADDRESS` | OPTIONAL FLAGS | If IPv4 route exchange is enabled for IPv6-based BGP, the IPv4 next hop address of the peer router. |
| `gcloud compute routers update-bgp-peer` | `--peer-ipv6-nexthop-address=PEER_IPV6_NEXTHOP_ADDRESS` | OPTIONAL FLAGS | If IPv6 route exchange is enabled for IPv4-based BGP, the IPv6 next hop address of the peer router. |
| `gcloud compute routers update-bgp-peer` | `--region=REGION` | OPTIONAL FLAGS | Region of the router to operate on. |
| `gcloud compute routers update-bgp-peer` | `--set-advertisement-groups=[GROUP,...]` | OPTIONAL FLAGS | Comma-separated list of predefined groups of IP ranges to dynamically advertise on this peer, replacing any previously configured groups. |
| `gcloud compute routers update-bgp-peer` | `--set-advertisement-ranges=[CIDR_RANGE=DESC,...]` | OPTIONAL FLAGS | Comma-separated list of individual IP ranges, in CIDR format, to dynamically advertise on this peer. |
| `gcloud compute routers update-bgp-peer` | `--set-custom-learned-route-ranges=[CIDR_RANGE,...]` | OPTIONAL FLAGS | Comma-separated list of user-defined custom learned route IP address ranges for this BGP peer (for example, 192.0.2.1,198.51.100.0/24,2001:db8:abcd:12::/64), replacing any existing custom learned route ranges. |
| `gcloud compute routers update-bgp-peer` | `--add-advertisement-groups=[GROUP,...]` | OPTIONAL FLAGS | Comma-separated list of predefined groups of IP ranges to dynamically advertise on this peer. |
| `gcloud compute routers update-bgp-peer` | `--add-advertisement-ranges=[CIDR_RANGE=DESC,...]` | OPTIONAL FLAGS | Comma-separated list of individual IP ranges, in CIDR format, to dynamically advertise on this peer. |
| `gcloud compute routers update-bgp-peer` | `--remove-advertisement-groups=[GROUP,...]` | OPTIONAL FLAGS | Comma-separated list of predefined groups of IP ranges to remove from dynamic advertisement on this peer. |
| `gcloud compute routers update-bgp-peer` | `--remove-advertisement-ranges=[CIDR_RANGE,...]` | OPTIONAL FLAGS | Comma-separated list of individual IP ranges, in CIDR format, to remove from dynamic advertisement on this peer (for example, 192.168.0.0/16,10.0.2.0/24). |
| `gcloud compute routers update-bgp-peer` | `--add-custom-learned-route-ranges=[CIDR_RANGE,...]` | OPTIONAL FLAGS | Comma-separated list of user-defined IP address ranges to append to this BGP peer as custom learned routes (for example, 192.0.2.1,198.51.100.0/24,2001:db8:abcd:12::/64). |
| `gcloud compute routers update-bgp-peer` | `--remove-custom-learned-route-ranges=[CIDR_RANGE,...]` | OPTIONAL FLAGS | Comma-separated list of user-defined custom learned route IP address ranges to remove from this BGP peer (for example, 192.0.2.1,198.51.100.0/24,2001:db8:abcd:12::/64). |
| `gcloud compute routers update-bgp-peer` | `--bfd-min-receive-interval=BFD_MIN_RECEIVE_INTERVAL` | OPTIONAL FLAGS | The minimum receive interval between BFD control packets. |
| `gcloud compute routers update-bgp-peer` | `--bfd-min-transmit-interval=BFD_MIN_TRANSMIT_INTERVAL` | OPTIONAL FLAGS | The minimum transmit interval between BFD control packets. |
| `gcloud compute routers update-bgp-peer` | `--bfd-multiplier=BFD_MULTIPLIER` | OPTIONAL FLAGS | The number of consecutive BFD control packets that must be missed before BFD declares that a peer is unavailable. |
| `gcloud compute routers update-bgp-peer` | `--bfd-session-initialization-mode=BFD_SESSION_INITIALIZATION_MODE` | OPTIONAL FLAGS | The BFD session initialization mode for this BGP peer. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update-bgp-peer` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`NAME_ID`), also in their descriptions.
- Corrected from the official docs (the help text above is verbatim): the `--peer-asn` description ends with "for example --asn=64512", but this command has no `--asn` flag; the example value is for `--peer-asn` (`--peer-asn=64512`).
- Note on custom advertisement (not in the help text): `--advertisement-mode=CUSTOM` with only `--set-advertisement-ranges` "advertises only the IP address ranges you specify, omitting subnet ranges" (https://docs.cloud.google.com/network-connectivity/docs/router/concepts/advertised-routes). To keep advertising the subnets, also pass `--set-advertisement-groups=ALL_SUBNETS`.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/routers/update-bgp-peer (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
