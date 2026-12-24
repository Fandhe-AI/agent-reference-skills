---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/networks/subnets/create
---

# gcloud compute networks subnets create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute networks subnets create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute networks subnets create - define a subnet for a network in
        custom subnet mode

SYNOPSIS
    gcloud compute networks subnets create NAME --network=NETWORK
        [--[no-]allow-cidr-routes-overlap] [--description=DESCRIPTION]
        [--enable-flow-logs] [--enable-private-ip-google-access]
        [--external-ipv6-prefix=EXTERNAL_IPV6_PREFIX]
        [--internal-ipv6-prefix=INTERNAL_IPV6_PREFIX]
        [--ip-collection=IP_COLLECTION] [--ipv6-access-type=IPV6_ACCESS_TYPE]
        [--logging-aggregation-interval=LOGGING_AGGREGATION_INTERVAL]
        [--logging-filter-expr=LOGGING_FILTER_EXPR]
        [--logging-flow-sampling=LOGGING_FLOW_SAMPLING]
        [--logging-metadata=LOGGING_METADATA]
        [--logging-metadata-fields=[METADATA_FIELD,...]]
        [--private-ipv6-google-access-type=PRIVATE_IPV6_GOOGLE_ACCESS_TYPE]
        [--purpose=PURPOSE] [--range=RANGE] [--region=REGION]
        [--reserved-internal-range=RESERVED_INTERNAL_RANGE]
        [--resolve-subnet-mask=RESOLVE_SUBNET_MASK]
        [--resource-manager-tags=[KEY=VALUE,...]] [--role=ROLE]
        [--secondary-range=PROPERTY=VALUE,[...]]
        [--secondary-range-with-reserved-internal-range=RANGE_NAME=INTERNAL_RANGE_URL,
          [...]] [--stack-type=STACK_TYPE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute networks subnets create define a subnetwork for a network in
    custom subnet mode. Subnets must be uniquely named per region.

EXAMPLES
    To create the subnetwork subnet-1 with address range 10.10.0.0/24 in the
    network network-0, run:

        $ gcloud compute networks subnets create subnet-1 \
            --network=network-0 --range=10.10.0.0/24 --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the subnetwork to create.

REQUIRED FLAGS
     --network=NETWORK
        Virtual Private Cloud (VPC) network to which the subnetwork belongs.
        This must be the name or URI of an existing VPC network where the
        subnet is created. The specified network determines the routing domain,
        firewall scope, and isolation boundaries applied to the resources
        deployed in this subnet.

OPTIONAL FLAGS
     --[no-]allow-cidr-routes-overlap
        Allow or disallow this subnetwork's IP address ranges to conflict with
        existing custom routes (manually configured static routes or
        dynamically learned Cloud Router routes) in the VPC network. When
        enabled, the subnetwork is created even if its primary or secondary IP
        ranges overlap with existing custom routes. When disabled, creation is
        blocked if any overlapping custom routes are detected. Use
        --allow-cidr-routes-overlap to enable and
        --no-allow-cidr-routes-overlap to disable.

     --description=DESCRIPTION
        An optional description of this subnetwork.

     --enable-flow-logs
        Enable/disable VPC Flow Logs for this subnet. More information for VPC
        Flow Logs can be found at
        https://cloud.google.com/vpc/docs/using-flow-logs.

     --enable-private-ip-google-access
        Enable/disable access to Google Cloud APIs from this subnet for
        instances without a public ip address.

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
        Can only be specified if VPC Flow Logs for this subnetwork is enabled.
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

     --private-ipv6-google-access-type=PRIVATE_IPV6_GOOGLE_ACCESS_TYPE
        The private IPv6 google access type for the VMs in this subnet.
        PRIVATE_IPV6_GOOGLE_ACCESS_TYPE must be one of: disable,
        enable-bidirectional-access, enable-outbound-vm-access.

     --purpose=PURPOSE
        The purpose of this subnetwork. PURPOSE must be one of:

         GLOBAL_MANAGED_PROXY
            Reserved for Global Envoy-based Load Balancing.
         INTERNAL_HTTPS_LOAD_BALANCER
            Reserved for Internal HTTP(S) Load Balancing.
         PEER_MIGRATION
            Reserved for subnet migration between peered VPCs.
         PRIVATE
            Regular user created or automatically created subnet.
         PRIVATE_NAT
            Reserved for use as source range for Private NAT.
         PRIVATE_SERVICE_CONNECT
            Reserved for Private Service Connect Internal Load Balancing.
         REGIONAL_MANAGED_PROXY
            Reserved for Regional Envoy-based Load Balancing.

     --range=RANGE
        The IP space allocated to this subnetwork in CIDR format.

     --region=REGION
        Region of the subnetwork to create. If not specified, you might be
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

     --reserved-internal-range=RESERVED_INTERNAL_RANGE
        If set, the primary IP range of the subnetwork will be associated with
        the given internal range resource. If --range is set, the subnetwork
        will only use the given IP range, which must be contained by the IP
        range defined by the internal range resource. For example,
        --range=10.0.0.0/24 --reserved-internal-range
        //networkconnectivity.googleapis.com/projects/PROJECT/locations/global/internalRanges/RANGE
        If --range is not set, the subnetwork will use the entire IP range
        defined by the internal range resource. For example,
        --reserved-internal-range
        //networkconnectivity.googleapis.com/projects/PROJECT/locations/global/internalRanges/RANGE

     --resolve-subnet-mask=RESOLVE_SUBNET_MASK
        Resolve subnet mask can only be set when subnet is created. If set,
        DHCP configures VMs with the netmask of the subnet (instead of /32),
        which lets the VMs communicate directly with each other.
        RESOLVE_SUBNET_MASK must be one of:

         ARP_ALL_RANGES
            VMs connected to this subnet receive ARP responses from IP
            addresses in the following ranges:
            + the primary IPv4 address range
            + any secondary IPv4 address ranges that the VM is connected to

         ARP_PRIMARY_RANGE
            VMs connected to this subnet receive ARP responses from IP
            addresses in the primary IPv4 range only.

     --resource-manager-tags=[KEY=VALUE,...]
        A comma-separated list of Resource Manager tags to apply to the
        subnetwork.

     --role=ROLE
        The role of subnetwork. This field is required when the purpose is set
        to GLOBAL_MANAGED_PROXY, REGIONAL_MANAGED_PROXY or
        INTERNAL_HTTPS_LOAD_BALANCER. ROLE must be one of:

         ACTIVE
            The ACTIVE subnet that is currently used.
         BACKUP
            The BACKUP subnet that could be promoted to ACTIVE.

     --secondary-range=PROPERTY=VALUE,[...]
        Adds a secondary IP range to the subnetwork for use in IP aliasing.

        For example, --secondary-range range1=192.168.64.0/24 adds a secondary
        range 192.168.64.0/24 with name range1.

        * RANGE_NAME - Name of the secondary range.
        * RANGE - IP range in CIDR format.

     --secondary-range-with-reserved-internal-range=RANGE_NAME=INTERNAL_RANGE_URL,[...]
        Adds secondary IP ranges that are associated with internal range
        resources. For example, --secondary-range-with-reserved-internal-range
        range1=//networkconnectivity.googleapis.com/projects/PROJECT/locations/global/internalRanges/RANGE
        adds a secondary range with the reserved internal range resource.
        * RANGE_NAME - Name of the secondary range.
        * INTERNAL_RANGE_URL - URL of an internal range resource.

     --stack-type=STACK_TYPE
        The stack type for this subnet. Determines if IPv6 is enabled on the
        subnet. If not specified IPV4_ONLY will be used. STACK_TYPE must be one
        of:

         IPV4_IPV6
            New VMs in this subnet can have both IPv4 and IPv6 addresses
         IPV4_ONLY
            New VMs in this subnet will only be assigned IPv4 addresses
         IPV6_ONLY
            New VMs in this subnet will only be assigned IPv6 addresses

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute networks subnets create

        $ gcloud beta compute networks subnets create
```

### gcloud beta compute networks subnets create

```text
NAME
    gcloud beta compute networks subnets create - define a subnet for a network
        in custom subnet mode

SYNOPSIS
    gcloud beta compute networks subnets create NAME --network=NETWORK
        [--[no-]allow-cidr-routes-overlap] [--description=DESCRIPTION]
        [--enable-flow-logs] [--enable-private-ip-google-access]
        [--external-ipv6-prefix=EXTERNAL_IPV6_PREFIX]
        [--internal-ipv6-prefix=INTERNAL_IPV6_PREFIX]
        [--ip-collection=IP_COLLECTION] [--ipv6-access-type=IPV6_ACCESS_TYPE]
        [--ipv6-network-tier=IPV6_NETWORK_TIER]
        [--logging-aggregation-interval=LOGGING_AGGREGATION_INTERVAL]
        [--logging-filter-expr=LOGGING_FILTER_EXPR]
        [--logging-flow-sampling=LOGGING_FLOW_SAMPLING]
        [--logging-metadata=LOGGING_METADATA]
        [--logging-metadata-fields=[METADATA_FIELD,...]]
        [--private-ipv6-google-access-type=PRIVATE_IPV6_GOOGLE_ACCESS_TYPE]
        [--purpose=PURPOSE] [--range=RANGE] [--region=REGION]
        [--reserved-internal-range=RESERVED_INTERNAL_RANGE]
        [--resolve-subnet-mask=RESOLVE_SUBNET_MASK]
        [--resource-manager-tags=[KEY=VALUE,...]] [--role=ROLE]
        [--secondary-ipv6-range=rangeName=RANGE_NAME,
          ipv6CidrRange=IPV6_RANGE,ipCollection=IP_COLLECTION,[...]]
        [--secondary-range=PROPERTY=VALUE,[...]]
        [--secondary-range-with-reserved-internal-range=RANGE_NAME=INTERNAL_RANGE_URL,
          [...]] [--stack-type=STACK_TYPE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute networks subnets create

```text
NAME
    gcloud alpha compute networks subnets create - define a subnet for a
        network in custom subnet mode

SYNOPSIS
    gcloud alpha compute networks subnets create NAME --network=NETWORK
        [--aggregation-interval=AGGREGATION_INTERVAL]
        [--[no-]allow-cidr-routes-overlap] [--description=DESCRIPTION]
        [--enable-flow-logs] [--enable-private-ip-google-access]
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
        [--private-ipv6-google-access-type=PRIVATE_IPV6_GOOGLE_ACCESS_TYPE]
        [--purpose=PURPOSE] [--range=RANGE] [--region=REGION]
        [--reserved-internal-range=RESERVED_INTERNAL_RANGE]
        [--resolve-subnet-mask=RESOLVE_SUBNET_MASK]
        [--resource-manager-tags=[KEY=VALUE,...]] [--role=ROLE]
        [--secondary-ipv6-range=rangeName=RANGE_NAME,
          ipv6CidrRange=IPV6_RANGE,ipCollection=IP_COLLECTION,[...]]
        [--secondary-range=PROPERTY=VALUE,[...]]
        [--secondary-range-with-reserved-internal-range=RANGE_NAME=INTERNAL_RANGE_URL,
          [...]] [--stack-type=STACK_TYPE] [--enable-l2 : --vlan=VLAN]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute networks subnets create` | `NAME` | POSITIONAL ARGUMENTS | Name of the subnetwork to create. |
| `gcloud compute networks subnets create` | `--network=NETWORK` | REQUIRED FLAGS | Virtual Private Cloud (VPC) network to which the subnetwork belongs. |
| `gcloud compute networks subnets create` | `--[no-]allow-cidr-routes-overlap` | OPTIONAL FLAGS | Allow or disallow this subnetwork's IP address ranges to conflict with existing custom routes (manually configured static routes or dynamically learned Cloud Router routes) in the VPC network. |
| `gcloud compute networks subnets create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | An optional description of this subnetwork. |
| `gcloud compute networks subnets create` | `--enable-flow-logs` | OPTIONAL FLAGS | Enable/disable VPC Flow Logs for this subnet. |
| `gcloud compute networks subnets create` | `--enable-private-ip-google-access` | OPTIONAL FLAGS | Enable/disable access to Google Cloud APIs from this subnet for instances without a public ip address. |
| `gcloud compute networks subnets create` | `--external-ipv6-prefix=EXTERNAL_IPV6_PREFIX` | OPTIONAL FLAGS | The /64 external IPv6 CIDR range to assign to this subnet. |
| `gcloud compute networks subnets create` | `--internal-ipv6-prefix=INTERNAL_IPV6_PREFIX` | OPTIONAL FLAGS | The /64 internal IPv6 CIDR range to assign to this subnet. |
| `gcloud compute networks subnets create` | `--ip-collection=IP_COLLECTION` | OPTIONAL FLAGS | Resource reference to a public delegated prefix. |
| `gcloud compute networks subnets create` | `--ipv6-access-type=IPV6_ACCESS_TYPE` | OPTIONAL FLAGS | IPv6 access type can be specified only when the subnet is created, or when the subnet is first updated to have a stack type of IPV4\_IPV6. |
| `gcloud compute networks subnets create` | `--logging-aggregation-interval=LOGGING_AGGREGATION_INTERVAL` | OPTIONAL FLAGS | Can only be specified if VPC Flow Logs for this subnetwork is enabled. |
| `gcloud compute networks subnets create` | `--logging-filter-expr=LOGGING_FILTER_EXPR` | OPTIONAL FLAGS | Can only be specified if VPC Flow Logs for this subnetwork is enabled. |
| `gcloud compute networks subnets create` | `--logging-flow-sampling=LOGGING_FLOW_SAMPLING` | OPTIONAL FLAGS | Can only be specified if VPC Flow Logs for this subnetwork is enabled. |
| `gcloud compute networks subnets create` | `--logging-metadata=LOGGING_METADATA` | OPTIONAL FLAGS | Can only be specified if VPC Flow Logs for this subnetwork is enabled. |
| `gcloud compute networks subnets create` | `--logging-metadata-fields=[METADATA_FIELD,...]` | OPTIONAL FLAGS | Can only be specified if VPC Flow Logs for this subnetwork is enabled and "metadata" is set to CUSTOM\_METADATA. |
| `gcloud compute networks subnets create` | `--private-ipv6-google-access-type=PRIVATE_IPV6_GOOGLE_ACCESS_TYPE` | OPTIONAL FLAGS | The private IPv6 google access type for the VMs in this subnet. |
| `gcloud compute networks subnets create` | `--purpose=PURPOSE` | OPTIONAL FLAGS | The purpose of this subnetwork. |
| `gcloud compute networks subnets create` | `--range=RANGE` | OPTIONAL FLAGS | The IP space allocated to this subnetwork in CIDR format. |
| `gcloud compute networks subnets create` | `--region=REGION` | OPTIONAL FLAGS | Region of the subnetwork to create. |
| `gcloud compute networks subnets create` | `--reserved-internal-range=RESERVED_INTERNAL_RANGE` | OPTIONAL FLAGS | If set, the primary IP range of the subnetwork will be associated with the given internal range resource. |
| `gcloud compute networks subnets create` | `--resolve-subnet-mask=RESOLVE_SUBNET_MASK` | OPTIONAL FLAGS | Resolve subnet mask can only be set when subnet is created. |
| `gcloud compute networks subnets create` | `--resource-manager-tags=[KEY=VALUE,...]` | OPTIONAL FLAGS | A comma-separated list of Resource Manager tags to apply to the subnetwork. |
| `gcloud compute networks subnets create` | `--role=ROLE` | OPTIONAL FLAGS | The role of subnetwork. |
| `gcloud compute networks subnets create` | `--secondary-range=PROPERTY=VALUE,[...]` | OPTIONAL FLAGS | Adds a secondary IP range to the subnetwork for use in IP aliasing. |
| `gcloud compute networks subnets create` | `--secondary-range-with-reserved-internal-range=RANGE_NAME=INTERNAL_RANGE_URL,[...]` | OPTIONAL FLAGS | Adds secondary IP ranges that are associated with internal range resources. |
| `gcloud compute networks subnets create` | `--stack-type=STACK_TYPE` | OPTIONAL FLAGS | The stack type for this subnet. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/networks/subnets/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
