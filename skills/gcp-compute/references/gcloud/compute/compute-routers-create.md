---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/routers/create
---

# gcloud compute routers create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute routers create

```text
NAME
    gcloud compute routers create - create a Compute Engine router

SYNOPSIS
    gcloud compute routers create NAME
        (--ncc-gateway=NCC_GATEWAY | --network=NETWORK)
        [--advertisement-mode=MODE] [--asn=ASN] [--async]
        [--bgp-identifier-range=BGP_IDENTIFIER_RANGE]
        [--description=DESCRIPTION] [--encrypted-interconnect-router]
        [--keepalive-interval=KEEPALIVE_INTERVAL] [--region=REGION]
        [--resource-manager-tags=[KEY=VALUE,...]]
        [--set-advertisement-groups=[GROUP,...]]
        [--set-advertisement-ranges=[CIDR_RANGE=DESC,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute routers create is used to create a router to provide dynamic
    routing to VPN tunnels and interconnects.

POSITIONAL ARGUMENTS
     NAME
        Name of the router to create.

REQUIRED FLAGS
     Exactly one of these must be specified:

       --ncc-gateway=NCC_GATEWAY
          The NCC Gateway URI for this router.

       --network=NETWORK
          The network for this router

OPTIONAL FLAGS
     --advertisement-mode=MODE
        The new advertisement mode for this router. MODE must be one of:

         CUSTOM
            Custom (user-configured) BGP advertisements.
         DEFAULT
            Default (Google-managed) BGP advertisements.

     --asn=ASN
        The optional BGP autonomous system number (ASN) for this router. Must
        be a 16-bit or 32-bit private ASN as defined in
        https://tools.ietf.org/html/rfc6996, for example --asn=64512.

     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --bgp-identifier-range=BGP_IDENTIFIER_RANGE
        The range of valid BGP Identifiers for this Router. Must be a
        link-local IPv4 range from 169.254.0.0/16, of size at least /30, even
        if the BGP sessions are over IPv6. It must not overlap with any IPv4
        BGP session ranges. This is commonly called "router ID" by other
        vendors.

     --description=DESCRIPTION
        An optional description of this router.

     --encrypted-interconnect-router
        Indicates if a router is dedicated for use with encrypted interconnect
        attachments (VLAN attachments).

     --keepalive-interval=KEEPALIVE_INTERVAL
        The interval between BGP keepalive messages that are sent to the peer.
        If set, this value must be between 20 and 60 seconds. The default is 20
        seconds. See $ gcloud topic datetimes for information on duration
        formats.

        BGP systems exchange keepalive messages to determine whether a link or
        host has failed or is no longer available. Hold time is the length of
        time in seconds that the BGP session is considered operational without
        any activity. After the hold time expires, the session is dropped.

        Hold time is three times the interval at which keepalive messages are
        sent, and the hold time is the maximum number of seconds allowed to
        elapse between successive keepalive messages that BGP receives from a
        peer. BGP will use the smaller of either the local hold time value or
        the peer's hold time value as the hold time for the BGP connection
        between the two peers.

     --region=REGION
        Region of the router to create. If not specified, you might be prompted
        to select a region (interactive mode only).

        To avoid prompting when this flag is omitted, you can set the
        compute/region property:

            $ gcloud config set compute/region REGION

        A list of regions can be fetched by running:

            $ gcloud compute regions list

        To unset the property, run:

            $ gcloud config unset compute/region

        Alternatively, the region can be stored in the environment variable
        CLOUDSDK_COMPUTE_REGION.

     --resource-manager-tags=[KEY=VALUE,...]
        Comma-separated list of Resource Manager tags to attach to the router.
        Key-value pairs must be provided in the form
        tagKeys/{TagKey_Numeric_ID}=tagValues/{TagValue_Numeric_ID}. See
        Listing tag keys
        (https://cloud.google.com/resource-manager/docs/tags/tags-creating-and-managing#listing_keys).

     --set-advertisement-groups=[GROUP,...]
        The list of pre-defined groups of IP ranges to dynamically advertise on
        this router. This list can only be specified in custom advertisement
        mode.

        GROUP must be (only one value is supported):

         ALL_SUBNETS
            Automatically advertise all available subnets. This excludes any
            routes learned for subnets that use VPC Network Peering.

     --set-advertisement-ranges=[CIDR_RANGE=DESC,...]
        The list of individual IP ranges, in CIDR format, to dynamically
        advertise on this router. Each IP range can (optionally) be given a
        text description DESC. For example, to advertise a specific range, use
        --set-advertisement-ranges=192.168.10.0/24. To store a description with
        the range, use --set-advertisement-ranges=192.168.10.0/24=my-networks.
        This list can only be specified in custom advertisement mode.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute routers create

        $ gcloud beta compute routers create
```

### gcloud beta compute routers create

```text
NAME
    gcloud beta compute routers create - create a Compute Engine router

SYNOPSIS
    gcloud beta compute routers create NAME
        (--ncc-gateway=NCC_GATEWAY | --network=NETWORK)
        [--advertisement-mode=MODE] [--asn=ASN] [--async]
        [--bgp-identifier-range=BGP_IDENTIFIER_RANGE]
        [--description=DESCRIPTION] [--encrypted-interconnect-router]
        [--keepalive-interval=KEEPALIVE_INTERVAL] [--region=REGION]
        [--resource-manager-tags=[KEY=VALUE,...]]
        [--set-advertisement-groups=[GROUP,...]]
        [--set-advertisement-ranges=[CIDR_RANGE=DESC,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute routers create

```text
NAME
    gcloud alpha compute routers create - create a Compute Engine router

SYNOPSIS
    gcloud alpha compute routers create NAME
        (--ncc-gateway=NCC_GATEWAY | --network=NETWORK)
        [--advertisement-mode=MODE] [--asn=ASN] [--async]
        [--bgp-identifier-range=BGP_IDENTIFIER_RANGE]
        [--description=DESCRIPTION] [--encrypted-interconnect-router]
        [--keepalive-interval=KEEPALIVE_INTERVAL] [--region=REGION]
        [--resource-manager-tags=[KEY=VALUE,...]]
        [--set-advertisement-groups=[GROUP,...]]
        [--set-advertisement-ranges=[CIDR_RANGE=DESC,...]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute routers create` | `NAME` | POSITIONAL ARGUMENTS | Name of the router to create. |
| `gcloud compute routers create` | `--ncc-gateway=NCC_GATEWAY` | REQUIRED FLAGS | The NCC Gateway URI for this router. |
| `gcloud compute routers create` | `--network=NETWORK` | REQUIRED FLAGS | The network for this router |
| `gcloud compute routers create` | `--advertisement-mode=MODE` | OPTIONAL FLAGS | The new advertisement mode for this router. |
| `gcloud compute routers create` | `--asn=ASN` | OPTIONAL FLAGS | The optional BGP autonomous system number (ASN) for this router. |
| `gcloud compute routers create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud compute routers create` | `--bgp-identifier-range=BGP_IDENTIFIER_RANGE` | OPTIONAL FLAGS | The range of valid BGP Identifiers for this Router. |
| `gcloud compute routers create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | An optional description of this router. |
| `gcloud compute routers create` | `--encrypted-interconnect-router` | OPTIONAL FLAGS | Indicates if a router is dedicated for use with encrypted interconnect attachments (VLAN attachments). |
| `gcloud compute routers create` | `--keepalive-interval=KEEPALIVE_INTERVAL` | OPTIONAL FLAGS | The interval between BGP keepalive messages that are sent to the peer. |
| `gcloud compute routers create` | `--region=REGION` | OPTIONAL FLAGS | Region of the router to create. |
| `gcloud compute routers create` | `--resource-manager-tags=[KEY=VALUE,...]` | OPTIONAL FLAGS | Comma-separated list of Resource Manager tags to attach to the router. |
| `gcloud compute routers create` | `--set-advertisement-groups=[GROUP,...]` | OPTIONAL FLAGS | The list of pre-defined groups of IP ranges to dynamically advertise on this router. |
| `gcloud compute routers create` | `--set-advertisement-ranges=[CIDR_RANGE=DESC,...]` | OPTIONAL FLAGS | The list of individual IP ranges, in CIDR format, to dynamically advertise on this router. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/routers/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
