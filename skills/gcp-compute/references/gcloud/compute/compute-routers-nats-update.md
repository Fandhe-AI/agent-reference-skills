---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/routers/nats/update
---

# gcloud compute routers nats update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute routers nats update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute routers nats update - update a NAT on a Compute Engine
        router

SYNOPSIS
    gcloud compute routers nats update NAME --router=ROUTER [--async]
        [--auto-network-tier=AUTO_NETWORK_TIER]
        [--[no-]enable-dynamic-port-allocation]
        [--enable-endpoint-independent-mapping] [--enable-logging]
        [--log-filter=LOG_FILTER] [--region=REGION] [--rules=RULES]
        [--auto-allocate-nat-external-ips
          | --nat-external-ip-pool=IP_ADDRESS,[IP_ADDRESS,...]]
        [--clear-icmp-idle-timeout | --icmp-idle-timeout=ICMP_IDLE_TIMEOUT]
        [--clear-max-ports-per-vm | --max-ports-per-vm=MAX_PORTS_PER_VM]
        [--clear-min-ports-per-vm | --min-ports-per-vm=MIN_PORTS_PER_VM]
        [--clear-nat-external-drain-ip-pool
          | --nat-external-drain-ip-pool=NAT_EXTERNAL_DRAIN_IP_POOL,[...]]
        [--clear-nat-subnet-ip-ranges | --nat-all-subnet-ip-ranges
          | --nat-custom-subnet-ip-ranges=SUBNETWORK[:RANGE_NAME|:ALL],[...]
          | --nat-primary-subnet-ip-ranges]
        [--clear-nat64-subnet-ip-ranges | --nat64-all-v6-subnet-ip-ranges
          | --nat64-custom-v6-subnet-ip-ranges=SUBNETWORK,[SUBNETWORK,...]]
        [--clear-tcp-established-idle-timeout
          | --tcp-established-idle-timeout=TCP_ESTABLISHED_IDLE_TIMEOUT]
        [--clear-tcp-time-wait-timeout
          | --tcp-time-wait-timeout=TCP_TIME_WAIT_TIMEOUT]
        [--clear-tcp-transitory-idle-timeout
          | --tcp-transitory-idle-timeout=TCP_TRANSITORY_IDLE_TIMEOUT]
        [--clear-udp-idle-timeout | --udp-idle-timeout=UDP_IDLE_TIMEOUT]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute routers nats update is used to update a NAT in a Compute
    Engine router.

EXAMPLES
    Change subnetworks and IP address resources associated with NAT:

        $ gcloud compute routers nats update nat1 --router=my-router \
            --nat-external-ip-pool=ip-address2,ip-address3 \
            --nat-custom-subnet-ip-ranges=subnet-2,subnet-3:secondary-range-2 \
            --project=PROJECT_ID

    Change minimum default ports allocated per VM associated with NAT:

        $ gcloud compute routers nats update nat1 --router=my-router \
            --min-ports-per-vm=128 \
            --project=PROJECT_ID

    Change connection timeouts associated with NAT:

        $ gcloud compute routers nats update nat1 --router=my-router \
            --udp-idle-timeout=60s --icmp-idle-timeout=60s \
            --tcp-established-idle-timeout=60s \
            --tcp-transitory-idle-timeout=60s \
            --project=PROJECT_ID

    Reset connection timeouts associated NAT to default values:

        $ gcloud compute routers nats update nat1 --router=my-router \
            --clear-udp-idle-timeout --clear-icmp-idle-timeout \
            --clear-tcp-established-idle-timeout \
            --clear-tcp-transitory-idle-timeout \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the NAT to create

REQUIRED FLAGS
     --router=ROUTER
        Router to use for NAT.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --auto-network-tier=AUTO_NETWORK_TIER
        Network tier to use when automatically reserving NAT IP addresses.
        AUTO_NETWORK_TIER must be one of:

         PREMIUM
            High quality, Google-grade network tier with support for all
            networking products.
         STANDARD
            Public internet quality, with only limited support for other
            networking products.

     --[no-]enable-dynamic-port-allocation
        Enable dynamic port allocation.

        If not specified, Dynamic Port Allocation is disabled by default.

        Use --enable-dynamic-port-allocation to enable and
        --no-enable-dynamic-port-allocation to disable.

     --enable-endpoint-independent-mapping
        Enable endpoint-independent mapping for the NAT (as defined in RFC
        5128).

        If not specified, NATs have endpoint-independent mapping disabled by
        default.

        Use --no-enable-endpoint-independent-mapping to disable
        endpoint-independent mapping.

     --enable-logging
        Enable logging for the NAT. Logs will be exported to Stackdriver. NAT
        logging is disabled by default. To disable logging for the NAT, use $
        gcloud compute routers nats update MY-NAT --no-enable-logging \
        --router ROUTER --region REGION

     --log-filter=LOG_FILTER
        Filter for logs exported to stackdriver.

        The default is ALL.

        If logging is not enabled, filter settings will be persisted but will
        have no effect.

        Use --[no-]enable-logging to enable and disable logging.

        LOG_FILTER must be one of:

         ALL
            Export logs for all connections handled by this NAT.
         ERRORS_ONLY
            Export logs for connection failures only.
         TRANSLATIONS_ONLY
            Export logs for successful connections only.

     --region=REGION
        Region of the NAT to create. If not specified, you might be prompted to
        select a region (interactive mode only).

        To avoid prompting when this flag is omitted, you can set the
        compute/region property:

            $ gcloud config set compute/region REGION

        A list of regions can be fetched by running:

            $ gcloud compute regions list

        To unset the property, run:

            $ gcloud config unset compute/region

        Alternatively, the region can be stored in the environment variable
        CLOUDSDK_COMPUTE_REGION.

     --rules=RULES
        Path to YAML file containing NAT Rules applied to the NAT. The YAML
        file format must follow the REST API schema for NAT Rules. See API
        Discovery docs
        (https://www.googleapis.com/discovery/v1/apis/compute/alpha/rest) for
        reference.

     At most one of these can be specified:

       --auto-allocate-nat-external-ips
          Automatically allocate external IP addresses for Cloud NAT

       --nat-external-ip-pool=IP_ADDRESS,[IP_ADDRESS,...]
          External IP Addresses to use for Cloud NAT

     At most one of these can be specified:

       --clear-icmp-idle-timeout
          Clear timeout for ICMP connections

       --icmp-idle-timeout=ICMP_IDLE_TIMEOUT
          Timeout for ICMP connections. See
          https://cloud.google.com/sdk/gcloud/reference/topic/datetimes for
          information on duration formats.

     At most one of these can be specified:

       --clear-max-ports-per-vm
          Clear maximum ports to be allocated to a VM

       --max-ports-per-vm=MAX_PORTS_PER_VM
          Maximum ports to be allocated to a VM.

          This field can only be set when Dynamic Port Allocation is enabled
          and defaults to 65536. It must be set to a power of 2 that is greater
          than minPortsPerVm and at most 65536.

     At most one of these can be specified:

       --clear-min-ports-per-vm
          Clear minimum ports to be allocated to a VM

       --min-ports-per-vm=MIN_PORTS_PER_VM
          Minimum ports to be allocated to a VM.

          If Dynamic Port Allocation is disabled, this defaults to 64.

          If Dynamic Port Allocation is enabled, this defaults to 32 and must
          be set to a power of 2 that is at least 32 and lower than
          maxPortsPerVm.

     At most one of these can be specified:

       --clear-nat-external-drain-ip-pool
          Clear the drained NAT IPs

       --nat-external-drain-ip-pool=NAT_EXTERNAL_DRAIN_IP_POOL,[...]
          External IP Addresses to be drained

          These IPs must be valid external IPs that have been used as NAT IPs

     Options for IPv4 subnetwork ranges.

     At most one of these can be specified:

       --clear-nat-subnet-ip-ranges
          Clear IPv4 subnetwork ranges.

       --nat-all-subnet-ip-ranges
          Allow all IP ranges of all subnetworks in the region, including
          primary and secondary ranges, to use NAT.

       --nat-custom-subnet-ip-ranges=SUBNETWORK[:RANGE_NAME|:ALL],[...]
          List of subnetwork primary and secondary IP ranges to be allowed to
          use NAT.

          + SUBNETWORK:ALL - specifying a subnetwork name with ALL includes
            the primary range and all secondary ranges of the subnet.
          + SUBNETWORK - including a subnetwork name includes only the
            primary subnet range of the subnetwork.
          + SUBNETWORK:RANGE_NAME - specifying a subnetwork and secondary
            range name includes only that secondary range. It does not include
            the primary range of the subnet.

       --nat-primary-subnet-ip-ranges
          Allow only primary IP ranges of all subnetworks in the region to use
          NAT.

     Options for IPv6 subnetwork ranges.

     At most one of these can be specified:

       --clear-nat64-subnet-ip-ranges
          Clear IPv6 subnetwork ranges.

       --nat64-all-v6-subnet-ip-ranges
          Allow all IPv6 subnetwork ranges in the region to use NAT.

       --nat64-custom-v6-subnet-ip-ranges=SUBNETWORK,[SUBNETWORK,...]
          List of subnetworks with IPv6 ranges to be allowed to use NAT.

     At most one of these can be specified:

       --clear-tcp-established-idle-timeout
          Clear timeout for TCP established connections

       --tcp-established-idle-timeout=TCP_ESTABLISHED_IDLE_TIMEOUT
          Timeout for TCP established connections. See
          https://cloud.google.com/sdk/gcloud/reference/topic/datetimes for
          information on duration formats.

     At most one of these can be specified:

       --clear-tcp-time-wait-timeout
          Clear timeout for TCP connections in the TIME_WAIT state

       --tcp-time-wait-timeout=TCP_TIME_WAIT_TIMEOUT
          Timeout for TCP connections in the TIME_WAIT state. See
          https://cloud.google.com/sdk/gcloud/reference/topic/datetimes for
          information on duration formats.

     At most one of these can be specified:

       --clear-tcp-transitory-idle-timeout
          Clear timeout for TCP transitory connections

       --tcp-transitory-idle-timeout=TCP_TRANSITORY_IDLE_TIMEOUT
          Timeout for TCP transitory connections. See
          https://cloud.google.com/sdk/gcloud/reference/topic/datetimes for
          information on duration formats.

     At most one of these can be specified:

       --clear-udp-idle-timeout
          Clear timeout for UDP connections

       --udp-idle-timeout=UDP_IDLE_TIMEOUT
          Timeout for UDP connections. See
          https://cloud.google.com/sdk/gcloud/reference/topic/datetimes for
          information on duration formats.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command, when specified without alpha or beta, uses the
    compute/v1/routers API. The full documentation for this API can be found
    at: https://cloud.google.com/compute/docs/reference/rest/v1/routers/

    The beta command uses the compute/beta/routers API. The full documentation
    for this API can be found at:
    https://cloud.google.com/compute/docs/reference/rest/beta/routers/

    The alpha command uses the compute/alpha/routers API. Full documentation is
    not available for the alpha API.

NOTES
    These variants are also available:

        $ gcloud alpha compute routers nats update

        $ gcloud beta compute routers nats update
```

### gcloud beta compute routers nats update

```text
NAME
    gcloud beta compute routers nats update - update a NAT on a Compute Engine
        router

SYNOPSIS
    gcloud beta compute routers nats update NAME --router=ROUTER [--async]
        [--auto-network-tier=AUTO_NETWORK_TIER]
        [--[no-]enable-dynamic-port-allocation]
        [--enable-endpoint-independent-mapping] [--enable-logging]
        [--log-filter=LOG_FILTER] [--region=REGION] [--rules=RULES]
        [--auto-allocate-nat-external-ips
          | --nat-external-ip-pool=IP_ADDRESS,[IP_ADDRESS,...]]
        [--clear-icmp-idle-timeout | --icmp-idle-timeout=ICMP_IDLE_TIMEOUT]
        [--clear-max-ports-per-vm | --max-ports-per-vm=MAX_PORTS_PER_VM]
        [--clear-min-ports-per-vm | --min-ports-per-vm=MIN_PORTS_PER_VM]
        [--clear-nat-external-drain-ip-pool
          | --nat-external-drain-ip-pool=NAT_EXTERNAL_DRAIN_IP_POOL,[...]]
        [--clear-nat-subnet-ip-ranges | --nat-all-subnet-ip-ranges
          | --nat-custom-subnet-ip-ranges=SUBNETWORK[:RANGE_NAME|:ALL],[...]
          | --nat-primary-subnet-ip-ranges]
        [--clear-nat64-subnet-ip-ranges | --nat64-all-v6-subnet-ip-ranges
          | --nat64-custom-v6-subnet-ip-ranges=SUBNETWORK,[SUBNETWORK,...]]
        [--clear-tcp-established-idle-timeout
          | --tcp-established-idle-timeout=TCP_ESTABLISHED_IDLE_TIMEOUT]
        [--clear-tcp-time-wait-timeout
          | --tcp-time-wait-timeout=TCP_TIME_WAIT_TIMEOUT]
        [--clear-tcp-transitory-idle-timeout
          | --tcp-transitory-idle-timeout=TCP_TRANSITORY_IDLE_TIMEOUT]
        [--clear-udp-idle-timeout | --udp-idle-timeout=UDP_IDLE_TIMEOUT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute routers nats update

```text
NAME
    gcloud alpha compute routers nats update - update a NAT on a Compute Engine
        router

SYNOPSIS
    gcloud alpha compute routers nats update NAME --router=ROUTER [--async]
        [--auto-network-tier=AUTO_NETWORK_TIER]
        [--[no-]enable-dynamic-port-allocation]
        [--enable-endpoint-independent-mapping] [--enable-logging]
        [--log-filter=LOG_FILTER] [--region=REGION] [--rules=RULES]
        [--auto-allocate-nat-external-ips
          | --nat-external-ip-pool=IP_ADDRESS,[IP_ADDRESS,...]]
        [--clear-icmp-idle-timeout | --icmp-idle-timeout=ICMP_IDLE_TIMEOUT]
        [--clear-max-ports-per-vm | --max-ports-per-vm=MAX_PORTS_PER_VM]
        [--clear-min-ports-per-vm | --min-ports-per-vm=MIN_PORTS_PER_VM]
        [--clear-nat-external-drain-ip-pool
          | --nat-external-drain-ip-pool=NAT_EXTERNAL_DRAIN_IP_POOL,[...]]
        [--clear-nat-subnet-ip-ranges | --nat-all-subnet-ip-ranges
          | --nat-custom-subnet-ip-ranges=SUBNETWORK[:RANGE_NAME|:ALL],[...]
          | --nat-primary-subnet-ip-ranges]
        [--clear-nat64-subnet-ip-ranges | --nat64-all-v6-subnet-ip-ranges
          | --nat64-custom-v6-subnet-ip-ranges=SUBNETWORK,[SUBNETWORK,...]]
        [--clear-tcp-established-idle-timeout
          | --tcp-established-idle-timeout=TCP_ESTABLISHED_IDLE_TIMEOUT]
        [--clear-tcp-time-wait-timeout
          | --tcp-time-wait-timeout=TCP_TIME_WAIT_TIMEOUT]
        [--clear-tcp-transitory-idle-timeout
          | --tcp-transitory-idle-timeout=TCP_TRANSITORY_IDLE_TIMEOUT]
        [--clear-udp-idle-timeout | --udp-idle-timeout=UDP_IDLE_TIMEOUT]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute routers nats update` | `NAME` | POSITIONAL ARGUMENTS | Name of the NAT to create |
| `gcloud compute routers nats update` | `--router=ROUTER` | REQUIRED FLAGS | Router to use for NAT. |
| `gcloud compute routers nats update` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud compute routers nats update` | `--auto-network-tier=AUTO_NETWORK_TIER` | OPTIONAL FLAGS | Network tier to use when automatically reserving NAT IP addresses. |
| `gcloud compute routers nats update` | `--[no-]enable-dynamic-port-allocation` | OPTIONAL FLAGS | Enable dynamic port allocation. |
| `gcloud compute routers nats update` | `--enable-endpoint-independent-mapping` | OPTIONAL FLAGS | Enable endpoint-independent mapping for the NAT (as defined in RFC 5128). |
| `gcloud compute routers nats update` | `--enable-logging` | OPTIONAL FLAGS | Enable logging for the NAT. |
| `gcloud compute routers nats update` | `--log-filter=LOG_FILTER` | OPTIONAL FLAGS | Filter for logs exported to stackdriver. |
| `gcloud compute routers nats update` | `--region=REGION` | OPTIONAL FLAGS | Region of the NAT to create. |
| `gcloud compute routers nats update` | `--rules=RULES` | OPTIONAL FLAGS | Path to YAML file containing NAT Rules applied to the NAT. |
| `gcloud compute routers nats update` | `--auto-allocate-nat-external-ips` | OPTIONAL FLAGS | Automatically allocate external IP addresses for Cloud NAT |
| `gcloud compute routers nats update` | `--nat-external-ip-pool=IP_ADDRESS,[IP_ADDRESS,...]` | OPTIONAL FLAGS | External IP Addresses to use for Cloud NAT |
| `gcloud compute routers nats update` | `--clear-icmp-idle-timeout` | OPTIONAL FLAGS | Clear timeout for ICMP connections |
| `gcloud compute routers nats update` | `--icmp-idle-timeout=ICMP_IDLE_TIMEOUT` | OPTIONAL FLAGS | Timeout for ICMP connections. |
| `gcloud compute routers nats update` | `--clear-max-ports-per-vm` | OPTIONAL FLAGS | Clear maximum ports to be allocated to a VM |
| `gcloud compute routers nats update` | `--max-ports-per-vm=MAX_PORTS_PER_VM` | OPTIONAL FLAGS | Maximum ports to be allocated to a VM. |
| `gcloud compute routers nats update` | `--clear-min-ports-per-vm` | OPTIONAL FLAGS | Clear minimum ports to be allocated to a VM |
| `gcloud compute routers nats update` | `--min-ports-per-vm=MIN_PORTS_PER_VM` | OPTIONAL FLAGS | Minimum ports to be allocated to a VM. |
| `gcloud compute routers nats update` | `--clear-nat-external-drain-ip-pool` | OPTIONAL FLAGS | Clear the drained NAT IPs |
| `gcloud compute routers nats update` | `--nat-external-drain-ip-pool=NAT_EXTERNAL_DRAIN_IP_POOL,[...]` | OPTIONAL FLAGS | External IP Addresses to be drained |
| `gcloud compute routers nats update` | `--clear-nat-subnet-ip-ranges` | OPTIONAL FLAGS | Clear IPv4 subnetwork ranges. |
| `gcloud compute routers nats update` | `--nat-all-subnet-ip-ranges` | OPTIONAL FLAGS | Allow all IP ranges of all subnetworks in the region, including primary and secondary ranges, to use NAT. |
| `gcloud compute routers nats update` | `--nat-custom-subnet-ip-ranges=SUBNETWORK[:RANGE_NAME\|:ALL],[...]` | OPTIONAL FLAGS | List of subnetwork primary and secondary IP ranges to be allowed to use NAT. |
| `gcloud compute routers nats update` | `--nat-primary-subnet-ip-ranges` | OPTIONAL FLAGS | Allow only primary IP ranges of all subnetworks in the region to use NAT. |
| `gcloud compute routers nats update` | `--clear-nat64-subnet-ip-ranges` | OPTIONAL FLAGS | Clear IPv6 subnetwork ranges. |
| `gcloud compute routers nats update` | `--nat64-all-v6-subnet-ip-ranges` | OPTIONAL FLAGS | Allow all IPv6 subnetwork ranges in the region to use NAT. |
| `gcloud compute routers nats update` | `--nat64-custom-v6-subnet-ip-ranges=SUBNETWORK,[SUBNETWORK,...]` | OPTIONAL FLAGS | List of subnetworks with IPv6 ranges to be allowed to use NAT. |
| `gcloud compute routers nats update` | `--clear-tcp-established-idle-timeout` | OPTIONAL FLAGS | Clear timeout for TCP established connections |
| `gcloud compute routers nats update` | `--tcp-established-idle-timeout=TCP_ESTABLISHED_IDLE_TIMEOUT` | OPTIONAL FLAGS | Timeout for TCP established connections. |
| `gcloud compute routers nats update` | `--clear-tcp-time-wait-timeout` | OPTIONAL FLAGS | Clear timeout for TCP connections in the TIME\_WAIT state |
| `gcloud compute routers nats update` | `--tcp-time-wait-timeout=TCP_TIME_WAIT_TIMEOUT` | OPTIONAL FLAGS | Timeout for TCP connections in the TIME\_WAIT state. |
| `gcloud compute routers nats update` | `--clear-tcp-transitory-idle-timeout` | OPTIONAL FLAGS | Clear timeout for TCP transitory connections |
| `gcloud compute routers nats update` | `--tcp-transitory-idle-timeout=TCP_TRANSITORY_IDLE_TIMEOUT` | OPTIONAL FLAGS | Timeout for TCP transitory connections. |
| `gcloud compute routers nats update` | `--clear-udp-idle-timeout` | OPTIONAL FLAGS | Clear timeout for UDP connections |
| `gcloud compute routers nats update` | `--udp-idle-timeout=UDP_IDLE_TIMEOUT` | OPTIONAL FLAGS | Timeout for UDP connections. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/routers/nats/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
