---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/networks/create
---

# gcloud compute networks create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute networks create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute networks create - create a Compute Engine network

SYNOPSIS
    gcloud compute networks create NAME
        [--bgp-routing-mode=MODE; default="regional"]
        [--description=DESCRIPTION] [--[no-]enable-ula-internal-ipv6]
        [--internal-ipv6-range=INTERNAL_IPV6_RANGE] [--mtu=MTU]
        [--network-firewall-policy-enforcement-order=NETWORK_FIREWALL_POLICY_ENFORCEMENT_ORDER]
        [--network-profile=NETWORK_PROFILE] [--range=RANGE]
        [--resource-manager-tags=[KEY=VALUE,...]] [--subnet-mode=MODE]
        [--bgp-best-path-selection-mode=BGP_BEST_PATH_SELECTION_MODE
          --[no-]bgp-bps-always-compare-med
          --bgp-bps-inter-region-cost=BGP_BPS_INTER_REGION_COST]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute networks create is used to create virtual networks. A
    network performs the same function that a router does in a home network: it
    describes the network range and gateway IP address, handles communication
    between instances, and serves as a gateway between instances and callers
    outside the network.

EXAMPLES
    To create a regional auto subnet mode network with the name 'network-name',
    run:

        $ gcloud compute networks create network-name \
            --project=PROJECT_ID

    To create a global custom subnet mode network with the name 'network-name',
    run:

        $ gcloud compute networks create network-name \
            --bgp-routing-mode=global --subnet-mode=custom \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the network to create.

FLAGS
     --bgp-routing-mode=MODE; default="regional"
        The BGP routing mode for this network. If not specified, defaults to
        regional.

        MODE must be one of:

         global
            Cloud Routers in this network advertise subnetworks from all
            regions to their BGP peers, and program instances in all regions
            with the router's best learned BGP routes.
         regional
            Cloud Routers in this network advertise subnetworks from their
            local region only to their BGP peers, and program instances in
            their local region only with the router's best learned BGP routes.

     --description=DESCRIPTION
        An optional, textual description for the network.

     --[no-]enable-ula-internal-ipv6
        Enable/disable ULA internal IPv6 on this network. Enabling this feature
        will assign a /48 from google defined ULA prefix fd20::/20.

        Use --enable-ula-internal-ipv6 to enable and
        --no-enable-ula-internal-ipv6 to disable.

     --internal-ipv6-range=INTERNAL_IPV6_RANGE
        When enabling ULA internal IPv6, caller can optionally specify the /48
        range they want from the google defined ULA prefix fd20::/20.
        ULA_IPV6_RANGE must be a valid /48 ULA IPv6 address and within the
        fd20::/20. Operation will fail if the speficied /48 is already in used
        by another resource. If the field is not speficied, then a /48 range
        will be randomly allocated from fd20::/20 and returned via this field.

     --mtu=MTU
        Maximum transmission unit (MTU) is the size of the largest IP packet
        that can be transmitted on this network. Default value is 1460 bytes.
        The minimum value is 1300 bytes and the maximum value is 8896 bytes.
        The MTU advertised via DHCP to all instances attached to this network.

     --network-firewall-policy-enforcement-order=NETWORK_FIREWALL_POLICY_ENFORCEMENT_ORDER
        Network firewall policy enforcement order for the network. Specify a
        string enum value. Accepted values are AFTER_CLASSIC_FIREWALL and
        BEFORE_CLASSIC_FIREWALL. Use AFTER_CLASSIC_FIREWALL to enforce the
        policy after classic VPC firewall rules, or BEFORE_CLASSIC_FIREWALL to
        enforce it before classic VPC firewall rules. The default is
        AFTER_CLASSIC_FIREWALL. NETWORK_FIREWALL_POLICY_ENFORCEMENT_ORDER must
        be one of:

         AFTER_CLASSIC_FIREWALL
            Network Firewall Policy is enforced after classic firewall.
         BEFORE_CLASSIC_FIREWALL
            Network Firewall Policy is enforced before classic firewall.

     --network-profile=NETWORK_PROFILE
        Resource name or fully qualified URI of the network profile to apply to
        this VPC network. This profile encapsulates a predefined set of
        specialized networking configurations and performance capabilities.
        Provided as a single string, it accepts either a short resource name
        resolved within the current project (for example,
        high-performance-profile) or a complete resource URI.

     --range=RANGE
        Specifies the IPv4 address range of legacy mode networks. The range
        must be specified in CIDR format:
        http://en.wikipedia.org/wiki/Classless_Inter-Domain_Routing

        This flag only works if mode is legacy
        (https://cloud.google.com/compute/docs/vpc/legacy).

        Using legacy networks is **DEPRECATED**, given that many newer Google
        Cloud Platform features are not supported on legacy networks. Please be
        advised that legacy networks may not be supported in the future.

     --resource-manager-tags=[KEY=VALUE,...]
        A comma-separated list of Resource Manager tags to apply to the
        network.

     --subnet-mode=MODE
        The subnet mode of the network. If not specified, defaults to AUTO.

        MODE must be one of:

         auto
            Subnets are created automatically. This is the recommended
            selection.
         custom
            Create subnets manually.
         legacy
            [Deprecated] Create an old style network that has a range and
            cannot have subnets. This is not recommended for new networks.

     BGP Best Path Selection flags

     --bgp-best-path-selection-mode=BGP_BEST_PATH_SELECTION_MODE
        The BGP best path selection algorithm to be employed.
        BGP_BEST_PATH_SELECTION_MODE must be one of:

         LEGACY
            Dynamic routes are ranked based on the multiple exit-discriminator
            (MED) BGP attribute. When global routing is enabled, the MED of the
            routes received from other regions is the original MED plus the
            region-to-region cost.
         STANDARD
            Dynamic routes are ranked based on AS Path, Origin, Neighbor ASN
            and MED BGP attributes. When global routing is enabled,
            region-to-region cost is used as a tiebreaker. This mode offers
            customizations to fine-tune BGP best path routing with additional
            flags like --bgp-bps-always-compare-med and
            --bgp-bps-inter-region-cost

     --[no-]bgp-bps-always-compare-med
        Enables/disables the comparison of MED across routes with different
        Neighbor ASNs. This value can only be set if the
        --bgp-best-path-selection-mode is STANDARD. Use
        --bgp-bps-always-compare-med to enable and
        --no-bgp-bps-always-compare-med to disable.

     --bgp-bps-inter-region-cost=BGP_BPS_INTER_REGION_COST
        Defines the preferred approach for handling inter-region cost in the
        selection process. This value can only be set if the
        --bgp-best-path-selection-mode is STANDARD. BGP_BPS_INTER_REGION_COST
        must be one of:

         ADD_COST_TO_MED
            Adds inter-region cost to the MED before comparing the MED value.
            When multiple routes have the same value after the Add-cost-to-med
            comparison, the route selection continues and prefers the route
            with lowest cost.
         DEFAULT
            MED is compared as originally received from peers. When multiple
            routes have the same MED, cost is evaluated as the next step.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute networks create

        $ gcloud beta compute networks create
```

### gcloud beta compute networks create

```text
NAME
    gcloud beta compute networks create - create a Compute Engine network

SYNOPSIS
    gcloud beta compute networks create NAME
        [--bgp-routing-mode=MODE; default="regional"]
        [--description=DESCRIPTION] [--[no-]enable-ula-internal-ipv6]
        [--internal-ipv6-range=INTERNAL_IPV6_RANGE] [--mtu=MTU]
        [--network-firewall-policy-enforcement-order=NETWORK_FIREWALL_POLICY_ENFORCEMENT_ORDER]
        [--network-profile=NETWORK_PROFILE] [--range=RANGE]
        [--resource-manager-tags=[KEY=VALUE,...]] [--subnet-mode=MODE]
        [--bgp-best-path-selection-mode=BGP_BEST_PATH_SELECTION_MODE
          --[no-]bgp-bps-always-compare-med
          --bgp-bps-inter-region-cost=BGP_BPS_INTER_REGION_COST]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute networks create

```text
NAME
    gcloud alpha compute networks create - create a Compute Engine network

SYNOPSIS
    gcloud alpha compute networks create NAME
        [--bgp-routing-mode=MODE; default="regional"]
        [--description=DESCRIPTION] [--[no-]enable-ula-internal-ipv6]
        [--internal-ipv6-range=INTERNAL_IPV6_RANGE] [--mtu=MTU]
        [--network-firewall-policy-enforcement-order=NETWORK_FIREWALL_POLICY_ENFORCEMENT_ORDER]
        [--network-profile=NETWORK_PROFILE] [--range=RANGE]
        [--resource-manager-tags=[KEY=VALUE,...]] [--subnet-mode=MODE]
        [--bgp-best-path-selection-mode=BGP_BEST_PATH_SELECTION_MODE
          --[no-]bgp-bps-always-compare-med
          --bgp-bps-inter-region-cost=BGP_BPS_INTER_REGION_COST]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute networks create` | `NAME` | POSITIONAL ARGUMENTS | Name of the network to create. |
| `gcloud compute networks create` | `--bgp-routing-mode=MODE` | FLAGS | The BGP routing mode for this network. Default: "regional". |
| `gcloud compute networks create` | `--description=DESCRIPTION` | FLAGS | An optional, textual description for the network. |
| `gcloud compute networks create` | `--[no-]enable-ula-internal-ipv6` | FLAGS | Enable/disable ULA internal IPv6 on this network. |
| `gcloud compute networks create` | `--internal-ipv6-range=INTERNAL_IPV6_RANGE` | FLAGS | When enabling ULA internal IPv6, caller can optionally specify the /48 range they want from the google defined ULA prefix fd20::/20. |
| `gcloud compute networks create` | `--mtu=MTU` | FLAGS | Maximum transmission unit (MTU) is the size of the largest IP packet that can be transmitted on this network. |
| `gcloud compute networks create` | `--network-firewall-policy-enforcement-order=NETWORK_FIREWALL_POLICY_ENFORCEMENT_ORDER` | FLAGS | Network firewall policy enforcement order for the network. |
| `gcloud compute networks create` | `--network-profile=NETWORK_PROFILE` | FLAGS | Resource name or fully qualified URI of the network profile to apply to this VPC network. |
| `gcloud compute networks create` | `--range=RANGE` | FLAGS | Specifies the IPv4 address range of legacy mode networks. (Deprecated in the help: "Using legacy networks is \*\*DEPRECATED\*\*, given that many newer Google Cloud Platform features are not supported on legacy networks."; see the Deprecated line in Notes.) |
| `gcloud compute networks create` | `--resource-manager-tags=[KEY=VALUE,...]` | FLAGS | A comma-separated list of Resource Manager tags to apply to the network. |
| `gcloud compute networks create` | `--subnet-mode=MODE` | FLAGS | The subnet mode of the network. |
| `gcloud compute networks create` | `--bgp-best-path-selection-mode=BGP_BEST_PATH_SELECTION_MODE` | FLAGS | The BGP best path selection algorithm to be employed. |
| `gcloud compute networks create` | `--[no-]bgp-bps-always-compare-med` | FLAGS | Enables/disables the comparison of MED across routes with different Neighbor ASNs. |
| `gcloud compute networks create` | `--bgp-bps-inter-region-cost=BGP_BPS_INTER_REGION_COST` | FLAGS | Defines the preferred approach for handling inter-region cost in the selection process. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Deprecated (quoted from the 596.0.1 help; the migration target is the one the help names): `gcloud compute networks create --subnet-mode legacy`: "[Deprecated] Create an old style network that has a range and cannot have subnets. This is not recommended for new networks."; `gcloud compute networks create --range`: "Using legacy networks is **DEPRECATED**, given that many newer Google Cloud Platform features are not supported on legacy networks. Please be advised that legacy networks may not be supported in the future.".
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/networks/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
