---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/networks/subnets/update
---

# gcloud compute networks subnets update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute networks subnets update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute networks subnets update - updates properties of an existing
        Compute Engine subnetwork

SYNOPSIS
    gcloud compute networks subnets update NAME
        [--add-secondary-ranges-with-reserved-internal-range=RANGE_NAME=INTERNAL_RANGE_URL,
          [...]] [--drain-timeout=DRAIN_TIMEOUT; default="0s"]
        [--external-ipv6-prefix=EXTERNAL_IPV6_PREFIX]
        [--internal-ipv6-prefix=INTERNAL_IPV6_PREFIX]
        [--ip-collection=IP_COLLECTION] [--ipv6-access-type=IPV6_ACCESS_TYPE]
        [--logging-aggregation-interval=LOGGING_AGGREGATION_INTERVAL]
        [--logging-filter-expr=LOGGING_FILTER_EXPR]
        [--logging-flow-sampling=LOGGING_FLOW_SAMPLING]
        [--logging-metadata=LOGGING_METADATA]
        [--logging-metadata-fields=[METADATA_FIELD,...]] [--region=REGION]
        [--stack-type=STACK_TYPE]
        [--add-secondary-ranges=PROPERTY=VALUE,[...]
          | --[no-]allow-cidr-routes-overlap | --[no-]enable-flow-logs
          | --[no-]enable-private-ip-google-access
          | --private-ipv6-google-access-type=PRIVATE_IPV6_GOOGLE_ACCESS_TYPE
          | --purpose=PURPOSE
          | --remove-secondary-ranges=RANGE_NAME,[RANGE_NAME,...]
          | --role=ROLE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute networks subnets update is used to update properties of an
    existing Compute Engine subnetwork.

EXAMPLES
    To enable external IPv6 addresses on the subnetwork example-subnet-1 in
    network-1, run

        $ gcloud compute networks subnets update example-subnet-1 \
            --stack-type=IPV4_IPV6 --ipv6-access-type=EXTERNAL \
            --region=REGION \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the subnetwork to update.

FLAGS
     --add-secondary-ranges-with-reserved-internal-range=RANGE_NAME=INTERNAL_RANGE_URL,[...]
        Adds secondary IP ranges that are associated with internal range
        resources.

        For example, --add-secondary-ranges-with-reserved-internal-range
        range1=//networkconnectivity.googleapis.com/projects/PROJECT/locations/global/internalRanges/RANGE
        adds a secondary range with the reserved internal range resource.

        * RANGE_NAME - Name of the secondary range.
        * INTERNAL_RANGE_URL - URL of an internal range resource.

     --drain-timeout=DRAIN_TIMEOUT; default="0s"
        The time period for draining traffic from Internal HTTP(S) Load
        Balancer proxies that are assigned addresses in the current ACTIVE
        subnetwork. For example, 1h, 60m and 3600s each specify a duration of 1
        hour for draining the traffic. Longer times reduce the number of
        proxies that are draining traffic at any one time, and so improve the
        availability of proxies for load balancing. The drain timeout is only
        applicable when the [--role=ACTIVE] flag is being used.

     --external-ipv6-prefix=EXTERNAL_IPV6_PREFIX
        The /64 external IPv6 CIDR range to assign to this subnet. The range
        must be associated with an IPv6 BYOIP sub-prefix that is defined by the
        --ip-collection flag. If you specify --ip-collection but not
        --external-ipv6-prefix, a random /64 range is allocated from the
        sub-prefix.

        For example, --external-ipv6-prefix=2600:1901:0:0:0:0:0:0/64

     --internal-ipv6-prefix=INTERNAL_IPV6_PREFIX
        The /64 internal IPv6 CIDR range to assign to this subnet. The range
        must be associated with an IPv6 BYOIP sub-prefix that is defined by the
        --ip-collection flag. If you specify --ip-collection but not
        --internal-ipv6-prefix, a random /64 range is allocated from the
        sub-prefix.

        For example, --internal-ipv6-prefix 2600:1901:0:0:0:0:0:0/64

     --ip-collection=IP_COLLECTION
        Resource reference to a public delegated prefix. The
        PublicDelegatedPrefix must be a sub-prefix in
        EXTERNAL_IPV6_SUBNETWORK_CREATION or INTERNAL_IPV6_SUBNETWORK_CREATION
        mode.

     --ipv6-access-type=IPV6_ACCESS_TYPE
        IPv6 access type can be specified only when the subnet is created, or
        when the subnet is first updated to have a stack type of IPV4_IPV6.
        Once set, the access type is immutable. IPV6_ACCESS_TYPE must be one
        of:

         EXTERNAL
            VMs in this subnet can have external IPv6.
         INTERNAL
            VMs in this subnet can have internal IPv6.

     --logging-aggregation-interval=LOGGING_AGGREGATION_INTERVAL
        Can only be specified if VPC Flow Logs for this subnetwork is enabled.
        Toggles the aggregation interval for collecting flow logs. Increasing
        the interval time will reduce the amount of generated flow logs for
        long lasting connections. Default is an interval of 5 seconds per
        connection. LOGGING_AGGREGATION_INTERVAL must be one of:
        interval-10-min, interval-15-min, interval-1-min, interval-30-sec,
        interval-5-min, interval-5-sec.

     --logging-filter-expr=LOGGING_FILTER_EXPR
        Can only be specified if VPC Flow Logs for this subnetwork is enabled.
        Export filter used to define which logs should be generated.

     --logging-flow-sampling=LOGGING_FLOW_SAMPLING
        Can only be specified if VPC Flow logs for this subnetwork is enabled.
        The value of the field must be in [0, 1]. Set the sampling rate of VPC
        flow logs within the subnetwork where 1.0 means all collected logs are
        reported and 0.0 means no logs are reported. Default is 0.5 which means
        half of all collected logs are reported.

     --logging-metadata=LOGGING_METADATA
        Can only be specified if VPC Flow Logs for this subnetwork is enabled.
        Configures whether metadata fields should be added to the reported
        logs. Default is to exclude all metadata. LOGGING_METADATA must be one
        of: custom, exclude-all, include-all.

     --logging-metadata-fields=[METADATA_FIELD,...]
        Can only be specified if VPC Flow Logs for this subnetwork is enabled
        and "metadata" is set to CUSTOM_METADATA. The comma-separated list of
        metadata fields that should be added to reported logs.

     --region=REGION
        Region of the subnetwork to update. If not specified, you might be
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

     --stack-type=STACK_TYPE
        The stack type for this subnet. Determines if IPv6 is enabled on the
        subnet. STACK_TYPE must be one of:

         IPV4_IPV6
            New VMs in this subnet can have both IPv4 and IPv6 addresses
         IPV4_ONLY
            New VMs in this subnet will only be assigned IPv4 addresses

     At most one of these can be specified:

       --add-secondary-ranges=PROPERTY=VALUE,[...]
          Adds secondary IP ranges to the subnetwork for use in IP aliasing.

          For example, --add-secondary-ranges range1=192.168.64.0/24 adds a
          secondary range 192.168.64.0/24 with name range1.

          + RANGE_NAME - Name of the secondary range.
          + RANGE - IP range in CIDR format.

       --[no-]allow-cidr-routes-overlap
          Allow or disallow this subnetwork's IP address ranges to overlap with
          existing custom routes in the VPC network. When enabled, the subnet
          can be updated even if its CIDR range conflicts with custom route
          destination ranges. When disabled, overlapping ranges are disallowed.
          Use --allow-cidr-routes-overlap to enable and
          --no-allow-cidr-routes-overlap to disable.

       --[no-]enable-flow-logs
          Enable/disable VPC Flow Logs for this subnet. If the subnet does not
          support VPC Flow Logs, this flag has no effect. For more information,
          see https://cloud.google.com/vpc/docs/using-flow-logs. Use
          --enable-flow-logs to enable and --no-enable-flow-logs to disable.

       --[no-]enable-private-ip-google-access
          Enable/disable access to Google Cloud APIs from this subnet for
          instances without a public ip address. Use
          --enable-private-ip-google-access to enable and
          --no-enable-private-ip-google-access to disable.

       --private-ipv6-google-access-type=PRIVATE_IPV6_GOOGLE_ACCESS_TYPE
          The private IPv6 google access type for the VMs in this subnet.
          PRIVATE_IPV6_GOOGLE_ACCESS_TYPE must be one of: disable,
          enable-bidirectional-access, enable-outbound-vm-access.

       --purpose=PURPOSE
          The purpose of the subnetwork can be changed in a few scenarios.
          PURPOSE must be one of:

           PRIVATE
              The default subnet type. Only PEER_MIGRATION subnets can be
              changed to PRIVATE.
           REGIONAL_MANAGED_PROXY
              The proxy-only subnet for regional HTTP(S) load balancers. Only
              INTERNAL_HTTPS_LOAD_BALANCER subnets can be changed to
              REGIONAL_MANAGED_PROXY.

       --remove-secondary-ranges=RANGE_NAME,[RANGE_NAME,...]
          Removes secondary ranges from the subnetwork.

          For example, --remove-secondary-ranges range2,range3 removes the
          secondary ranges with names range2 and range3.

       --role=ROLE
          The role is set to ACTIVE to update a BACKUP reserved address range
          to be the new ACTIVE address range. Note that the only supported
          value for this flag is ACTIVE since setting an address range to
          BACKUP is not supported.

          This field is only valid when updating a reserved IP address range
          used for the purpose of Internal HTTP(S) Load Balancer.

          ROLE must be (only one value is supported):

           ACTIVE
              The ACTIVE subnet that is currently used.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute networks subnets update

        $ gcloud beta compute networks subnets update
```

### gcloud beta compute networks subnets update

```text
NAME
    gcloud beta compute networks subnets update - updates properties of an
        existing Compute Engine subnetwork

SYNOPSIS
    gcloud beta compute networks subnets update NAME
        [--add-secondary-ranges-with-reserved-internal-range=RANGE_NAME=INTERNAL_RANGE_URL,
          [...]] [--drain-timeout=DRAIN_TIMEOUT; default="0s"]
        [--external-ipv6-prefix=EXTERNAL_IPV6_PREFIX]
        [--internal-ipv6-prefix=INTERNAL_IPV6_PREFIX]
        [--ip-collection=IP_COLLECTION] [--ipv6-access-type=IPV6_ACCESS_TYPE]
        [--ipv6-network-tier=IPV6_NETWORK_TIER]
        [--logging-aggregation-interval=LOGGING_AGGREGATION_INTERVAL]
        [--logging-filter-expr=LOGGING_FILTER_EXPR]
        [--logging-flow-sampling=LOGGING_FLOW_SAMPLING]
        [--logging-metadata=LOGGING_METADATA]
        [--logging-metadata-fields=[METADATA_FIELD,...]] [--region=REGION]
        [--stack-type=STACK_TYPE]
        [--add-secondary-ipv6-range=rangeName=RANGE_NAME,
          ipv6CidrRange=IPV6_RANGE,ipCollection=IP_COLLECTION,[...]
          | --add-secondary-ranges=PROPERTY=VALUE,[...]
          | --[no-]allow-cidr-routes-overlap | --[no-]enable-flow-logs
          | --[no-]enable-private-ip-google-access
          | --private-ipv6-google-access-type=PRIVATE_IPV6_GOOGLE_ACCESS_TYPE
          | --purpose=PURPOSE
          | --remove-secondary-ipv6-range=RANGE_NAME,[RANGE_NAME,...]
          | --remove-secondary-ranges=RANGE_NAME,[RANGE_NAME,...]
          | --role=ROLE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute networks subnets update

```text
NAME
    gcloud alpha compute networks subnets update - updates properties of an
        existing Compute Engine subnetwork

SYNOPSIS
    gcloud alpha compute networks subnets update NAME
        [--add-secondary-ranges-with-reserved-internal-range=RANGE_NAME=INTERNAL_RANGE_URL,
          [...]] [--aggregation-interval=AGGREGATION_INTERVAL]
        [--drain-timeout=DRAIN_TIMEOUT; default="0s"]
        [--external-ipv6-prefix=EXTERNAL_IPV6_PREFIX]
        [--flow-sampling=FLOW_SAMPLING]
        [--internal-ipv6-prefix=INTERNAL_IPV6_PREFIX]
        [--ip-collection=IP_COLLECTION] [--ipv6-access-type=IPV6_ACCESS_TYPE]
        [--ipv6-network-tier=IPV6_NETWORK_TIER]
        [--logging-aggregation-interval=LOGGING_AGGREGATION_INTERVAL]
        [--logging-filter-expr=LOGGING_FILTER_EXPR]
        [--logging-flow-sampling=LOGGING_FLOW_SAMPLING]
        [--logging-metadata=LOGGING_METADATA]
        [--logging-metadata-fields=[METADATA_FIELD,...]] [--metadata=METADATA]
        [--region=REGION] [--stack-type=STACK_TYPE]
        [--add-secondary-ipv6-range=rangeName=RANGE_NAME,
          ipv6CidrRange=IPV6_RANGE,ipCollection=IP_COLLECTION,[...]
          | --add-secondary-ranges=PROPERTY=VALUE,[...]
          | --[no-]allow-cidr-routes-overlap | --[no-]enable-flow-logs
          | --[no-]enable-private-ip-google-access
          | --private-ipv6-google-access-type=PRIVATE_IPV6_GOOGLE_ACCESS_TYPE
          | --purpose=PURPOSE
          | --remove-secondary-ipv6-range=RANGE_NAME,[RANGE_NAME,...]
          | --remove-secondary-ranges=RANGE_NAME,[RANGE_NAME,...]
          | --role=ROLE] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute networks subnets update` | `NAME` | POSITIONAL ARGUMENTS | Name of the subnetwork to update. |
| `gcloud compute networks subnets update` | `--add-secondary-ranges-with-reserved-internal-range=RANGE_NAME=INTERNAL_RANGE_URL,[...]` | FLAGS | Adds secondary IP ranges that are associated with internal range resources. |
| `gcloud compute networks subnets update` | `--drain-timeout=DRAIN_TIMEOUT` | FLAGS | The time period for draining traffic from Internal HTTP(S) Load Balancer proxies that are assigned addresses in the current ACTIVE subnetwork. Default: "0s". |
| `gcloud compute networks subnets update` | `--external-ipv6-prefix=EXTERNAL_IPV6_PREFIX` | FLAGS | The /64 external IPv6 CIDR range to assign to this subnet. |
| `gcloud compute networks subnets update` | `--internal-ipv6-prefix=INTERNAL_IPV6_PREFIX` | FLAGS | The /64 internal IPv6 CIDR range to assign to this subnet. |
| `gcloud compute networks subnets update` | `--ip-collection=IP_COLLECTION` | FLAGS | Resource reference to a public delegated prefix. |
| `gcloud compute networks subnets update` | `--ipv6-access-type=IPV6_ACCESS_TYPE` | FLAGS | IPv6 access type can be specified only when the subnet is created, or when the subnet is first updated to have a stack type of IPV4\_IPV6. |
| `gcloud compute networks subnets update` | `--logging-aggregation-interval=LOGGING_AGGREGATION_INTERVAL` | FLAGS | Can only be specified if VPC Flow Logs for this subnetwork is enabled. |
| `gcloud compute networks subnets update` | `--logging-filter-expr=LOGGING_FILTER_EXPR` | FLAGS | Can only be specified if VPC Flow Logs for this subnetwork is enabled. |
| `gcloud compute networks subnets update` | `--logging-flow-sampling=LOGGING_FLOW_SAMPLING` | FLAGS | Can only be specified if VPC Flow logs for this subnetwork is enabled. |
| `gcloud compute networks subnets update` | `--logging-metadata=LOGGING_METADATA` | FLAGS | Can only be specified if VPC Flow Logs for this subnetwork is enabled. |
| `gcloud compute networks subnets update` | `--logging-metadata-fields=[METADATA_FIELD,...]` | FLAGS | Can only be specified if VPC Flow Logs for this subnetwork is enabled and "metadata" is set to CUSTOM\_METADATA. |
| `gcloud compute networks subnets update` | `--region=REGION` | FLAGS | Region of the subnetwork to update. |
| `gcloud compute networks subnets update` | `--stack-type=STACK_TYPE` | FLAGS | The stack type for this subnet. |
| `gcloud compute networks subnets update` | `--add-secondary-ranges=PROPERTY=VALUE,[...]` | FLAGS | Adds secondary IP ranges to the subnetwork for use in IP aliasing. |
| `gcloud compute networks subnets update` | `--[no-]allow-cidr-routes-overlap` | FLAGS | Allow or disallow this subnetwork's IP address ranges to overlap with existing custom routes in the VPC network. |
| `gcloud compute networks subnets update` | `--[no-]enable-flow-logs` | FLAGS | Enable/disable VPC Flow Logs for this subnet. |
| `gcloud compute networks subnets update` | `--[no-]enable-private-ip-google-access` | FLAGS | Enable/disable access to Google Cloud APIs from this subnet for instances without a public ip address. |
| `gcloud compute networks subnets update` | `--private-ipv6-google-access-type=PRIVATE_IPV6_GOOGLE_ACCESS_TYPE` | FLAGS | The private IPv6 google access type for the VMs in this subnet. |
| `gcloud compute networks subnets update` | `--purpose=PURPOSE` | FLAGS | The purpose of the subnetwork can be changed in a few scenarios. |
| `gcloud compute networks subnets update` | `--remove-secondary-ranges=RANGE_NAME,[RANGE_NAME,...]` | FLAGS | Removes secondary ranges from the subnetwork. |
| `gcloud compute networks subnets update` | `--role=ROLE` | FLAGS | The role is set to ACTIVE to update a BACKUP reserved address range to be the new ACTIVE address range. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/networks/subnets/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
