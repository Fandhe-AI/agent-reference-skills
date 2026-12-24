---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/routers/update
---

# gcloud compute routers update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute routers update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAME_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute routers update - update a Compute Engine router

SYNOPSIS
    gcloud compute routers update NAME [--advertisement-mode=MODE] [--asn=ASN]
        [--async] [--bgp-identifier-range=BGP_IDENTIFIER_RANGE]
        [--keepalive-interval=KEEPALIVE_INTERVAL] [--region=REGION]
        [--set-advertisement-groups=[GROUP,...]]
        [--set-advertisement-ranges=[CIDR_RANGE=DESC,...]]
        [--add-advertisement-groups=[GROUP,...]
          | --add-advertisement-ranges=[CIDR_RANGE=DESC,...]
          | --remove-advertisement-groups=[GROUP,...]
          | --remove-advertisement-ranges=[CIDR_RANGE,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute routers update is used to update a Compute Engine router.

EXAMPLES
    To update a router named NAME_ID in region us-central1 to use custom
    advertisement mode and advertise all subnets plus the custom IP range
    192.168.10.0/24, run:

        $ gcloud compute routers update NAME_ID --region=us-central1 \
            --advertisement-mode=CUSTOM \
            --set-advertisement-groups=ALL_SUBNETS \
            --set-advertisement-ranges=192.168.10.0/24=my-custom-network \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the router to update.

FLAGS
     --advertisement-mode=MODE
        The BGP advertisement mode for this router, which determines how routes
        are advertised.

        MODE must be one of:

         CUSTOM
            Custom (user-configured) BGP advertisement mode, which advertises
            only explicitly defined route prefixes or subnet groups instead of
            all eligible VPC subnets (does not affect NCC transit dynamic
            routes).
         DEFAULT
            Default (Google-managed) BGP advertisement mode, which
            automatically advertises eligible VPC subnet routes.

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
        Region of the router to update. If not specified, you might be prompted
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

     --set-advertisement-groups=[GROUP,...]
        Comma-separated list of predefined groups of IP ranges to dynamically
        advertise on this router, replacing any previously configured groups.
        This flag can only be specified when operating in custom advertisement
        mode (or when setting --advertisement-mode=CUSTOM).

        GROUP must be (only one value is supported):

         ALL_SUBNETS
            Automatically advertise all available subnets. This excludes any
            routes learned for subnets that use VPC Network Peering.

     --set-advertisement-ranges=[CIDR_RANGE=DESC,...]
        Comma-separated list of individual IP ranges, in CIDR format, to
        dynamically advertise on this router. Each IP range can optionally
        include a text description DESC delimited by an equals sign (for
        example, --set-advertisement-ranges=192.168.10.0/24 or
        --set-advertisement-ranges=192.168.10.0/24=my-networks). Replaces
        existing custom advertisement ranges on this router. This flag can only
        be specified when operating in custom advertisement mode (enabled with
        --advertisement-mode=CUSTOM).

     At most one of these can be specified:

       --add-advertisement-groups=[GROUP,...]
          Comma-separated list of predefined groups of IP ranges to dynamically
          advertise on this router. This list is appended to any existing
          advertisements. This flag can only be specified when the router is
          operating in custom advertisement mode.

          GROUP must be (only one value is supported):

           ALL_SUBNETS
              Automatically advertise all available subnets. This excludes any
              routes learned for subnets that use VPC Network Peering.

       --add-advertisement-ranges=[CIDR_RANGE=DESC,...]
          Comma-separated list of individual IP ranges, in CIDR format, to
          dynamically advertise on this router. This list is appended to any
          existing advertisements. Each IP range can optionally include a text
          description DESC delimited by an equals sign (for example,
          192.168.10.0/24 or 192.168.10.0/24=my-networks). This flag can only
          be specified when the router is operating in custom advertisement
          mode.

       --remove-advertisement-groups=[GROUP,...]
          Comma-separated list of predefined groups of IP ranges to remove from
          dynamic advertisement on this router. Each group in the list must
          already exist in the current set of custom advertisements. This flag
          can only be specified when the router is operating in custom
          advertisement mode.

          GROUP must be (only one value is supported):

           ALL_SUBNETS
              Automatically advertise all available subnets. This excludes any
              routes learned for subnets that use VPC Network Peering.

       --remove-advertisement-ranges=[CIDR_RANGE,...]
          Comma-separated list of individual IP ranges, in CIDR format, to
          remove from dynamic advertisement on this router (for example,
          192.168.0.0/16,10.0.2.0/24). Each IP range must match an existing
          advertised CIDR range (do not include descriptions). This flag can
          only be specified when the router is operating in custom
          advertisement mode.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute routers update

        $ gcloud beta compute routers update
```

### gcloud beta compute routers update

```text
NAME
    gcloud beta compute routers update - update a Compute Engine router

SYNOPSIS
    gcloud beta compute routers update NAME [--advertisement-mode=MODE]
        [--asn=ASN] [--async] [--bgp-identifier-range=BGP_IDENTIFIER_RANGE]
        [--keepalive-interval=KEEPALIVE_INTERVAL] [--region=REGION]
        [--set-advertisement-groups=[GROUP,...]]
        [--set-advertisement-ranges=[CIDR_RANGE=DESC,...]]
        [--add-advertisement-groups=[GROUP,...]
          | --add-advertisement-ranges=[CIDR_RANGE=DESC,...]
          | --remove-advertisement-groups=[GROUP,...]
          | --remove-advertisement-ranges=[CIDR_RANGE,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute routers update

```text
NAME
    gcloud alpha compute routers update - update a Compute Engine router

SYNOPSIS
    gcloud alpha compute routers update NAME [--advertisement-mode=MODE]
        [--asn=ASN] [--async] [--bgp-identifier-range=BGP_IDENTIFIER_RANGE]
        [--keepalive-interval=KEEPALIVE_INTERVAL] [--region=REGION]
        [--set-advertisement-groups=[GROUP,...]]
        [--set-advertisement-ranges=[CIDR_RANGE=DESC,...]]
        [--add-advertisement-groups=[GROUP,...]
          | --add-advertisement-ranges=[CIDR_RANGE=DESC,...]
          | --remove-advertisement-groups=[GROUP,...]
          | --remove-advertisement-ranges=[CIDR_RANGE,...]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute routers update` | `NAME` | POSITIONAL ARGUMENTS | Name of the router to update. |
| `gcloud compute routers update` | `--advertisement-mode=MODE` | FLAGS | The BGP advertisement mode for this router, which determines how routes are advertised. |
| `gcloud compute routers update` | `--asn=ASN` | FLAGS | The optional BGP autonomous system number (ASN) for this router. |
| `gcloud compute routers update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud compute routers update` | `--bgp-identifier-range=BGP_IDENTIFIER_RANGE` | FLAGS | The range of valid BGP Identifiers for this Router. |
| `gcloud compute routers update` | `--keepalive-interval=KEEPALIVE_INTERVAL` | FLAGS | The interval between BGP keepalive messages that are sent to the peer. |
| `gcloud compute routers update` | `--region=REGION` | FLAGS | Region of the router to update. |
| `gcloud compute routers update` | `--set-advertisement-groups=[GROUP,...]` | FLAGS | Comma-separated list of predefined groups of IP ranges to dynamically advertise on this router, replacing any previously configured groups. |
| `gcloud compute routers update` | `--set-advertisement-ranges=[CIDR_RANGE=DESC,...]` | FLAGS | Comma-separated list of individual IP ranges, in CIDR format, to dynamically advertise on this router. |
| `gcloud compute routers update` | `--add-advertisement-groups=[GROUP,...]` | FLAGS | Comma-separated list of predefined groups of IP ranges to dynamically advertise on this router. |
| `gcloud compute routers update` | `--add-advertisement-ranges=[CIDR_RANGE=DESC,...]` | FLAGS | Comma-separated list of individual IP ranges, in CIDR format, to dynamically advertise on this router. |
| `gcloud compute routers update` | `--remove-advertisement-groups=[GROUP,...]` | FLAGS | Comma-separated list of predefined groups of IP ranges to remove from dynamic advertisement on this router. |
| `gcloud compute routers update` | `--remove-advertisement-ranges=[CIDR_RANGE,...]` | FLAGS | Comma-separated list of individual IP ranges, in CIDR format, to remove from dynamic advertisement on this router (for example, 192.168.0.0/16,10.0.2.0/24). |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`NAME_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/routers/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
