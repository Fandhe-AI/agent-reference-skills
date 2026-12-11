---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/interconnects/attachments/partner
---

# gcloud compute interconnects attachments partner

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute interconnects attachments partner create

```text
NAME
    gcloud compute interconnects attachments partner create - create a Compute
        Engine partner interconnect attachment

SYNOPSIS
    gcloud compute interconnects attachments partner create NAME
        --edge-availability-domain=AVAILABILITY_DOMAIN --router=ROUTER
        [--candidate-cloud-router-ip-address=CANDIDATE_CLOUD_ROUTER_IP_ADDRESS]
        [--candidate-cloud-router-ipv6-address=CANDIDATE_CLOUD_ROUTER_IPV6_ADDRESS]
        [--candidate-customer-router-ip-address=CANDIDATE_CUSTOMER_ROUTER_IP_ADDRESS]
        [--candidate-customer-router-ipv6-address=CANDIDATE_CUSTOMER_ROUTER_IPV6_ADDRESS]
        [--description=DESCRIPTION] [--enable-admin] [--encryption=ENCRYPTION]
        [--ipsec-internal-addresses=[ADDRESSES]] [--mtu=MTU] [--region=REGION]
        [--resource-manager-tags=[KEY=VALUE,...]] [--stack-type=STACK_TYPE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute interconnects attachments partner create is used to create
    partner interconnect attachments. A partner interconnect attachment binds
    the underlying connectivity of a provider's Interconnect to a path into and
    out of the customer's cloud network.

POSITIONAL ARGUMENTS
     NAME
        Name of the interconnect attachment to create.

REQUIRED FLAGS
     --edge-availability-domain=AVAILABILITY_DOMAIN
        Desired edge availability domain for this attachment:
        availability-domain-1, availability-domain-2, any.

        In each metro where the Partner can connect to Google, there are two
        sets of redundant hardware. These sets are described as edge
        availability domain 1 and 2. Within a metro, Google will only schedule
        maintenance in one availability domain at a time. This guarantee does
        not apply to availability domains outside the metro; Google may perform
        maintenance in (say) New York availability domain 1 at the same time as
        Chicago availability domain 1.

        AVAILABILITY_DOMAIN must be one of:

         any
            Any Availability Domain
         availability-domain-1
            Edge Availability Domain 1
         availability-domain-2
            Edge Availability Domain 2

     --router=ROUTER
        Google Cloud Router to use for dynamic routing.

OPTIONAL FLAGS
     --candidate-cloud-router-ip-address=CANDIDATE_CLOUD_ROUTER_IP_ADDRESS
        Single IPv4 address + prefix length to be configured on the cloud
        router interface for this interconnect attachment. Example:
        203.0.113.1/29

     --candidate-cloud-router-ipv6-address=CANDIDATE_CLOUD_ROUTER_IPV6_ADDRESS
        Single IPv6 address + prefix length to be configured on the cloud
        router interface for this interconnect attachment. Example:
        2001:db8::1/125

     --candidate-customer-router-ip-address=CANDIDATE_CUSTOMER_ROUTER_IP_ADDRESS
        Single IPv4 address + prefix length to be configured on the customer
        router interface for this interconnect attachment. Example:
        203.0.113.2/29

     --candidate-customer-router-ipv6-address=CANDIDATE_CUSTOMER_ROUTER_IPV6_ADDRESS
        Single IPv6 address + prefix length to be configured on the customer
        router interface for this interconnect attachment. Example:
        2001:db8::2/125

     --description=DESCRIPTION
        Human-readable plain-text description of attachment.

     --enable-admin
        Administrative status of the interconnect attachment. If not provided
        on creation, defaults to disabled. When this is enabled, the attachment
        is operational and will carry traffic. Use --no-enable-admin to disable
        it.

     --encryption=ENCRYPTION
        Indicates the user-supplied encryption option for this interconnect
        attachment (VLAN attachment).

        Possible values are:

        NONE - This is the default value, which means the interconnect
        attachment carries unencrypted traffic. VMs can send traffic to or
        receive traffic from such interconnect attachment.

        IPSEC - The interconnect attachment carries only traffic that is
        encrypted by an IPsec device; for example, an HA VPN gateway or
        third-party IPsec VPN. VMs cannot directly send traffic to or receive
        traffic from such an interconnect attachment. To use HA VPN over Cloud
        Interconnect, the interconnect attachment must be created with this
        option.

        ENCRYPTION must be one of: IPSEC, NONE.

     --ipsec-internal-addresses=[ADDRESSES]
        List of IP address range names that have been reserved for the
        interconnect attachment (VLAN attachment). Use this option only for an
        interconnect attachment that has its encryption option set as IPSEC.
        Currently only one internal IP address range can be specified for each
        attachment. When creating an HA VPN gateway for the interconnect
        attachment, if the attachment is configured to use a regional internal
        IP address, then the VPN gateway's IP address is allocated from the IP
        address range specified here. If this field is not specified when
        creating the interconnect attachment, then when creating any HA VPN
        gateways for this interconnect attachment, the HA VPN gateway's IP
        address is allocated from a regional external IP address pool.

     --mtu=MTU
        Maximum transmission unit (MTU) is the size of the largest IP packet
        passing through this interconnect attachment. Must be one of 1440,
        1460, 1500, or 8896. If not specified, the value will default to 1440.

     --region=REGION
        Region of the interconnect attachment to create. If not specified, you
        might be prompted to select a region (interactive mode only).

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
        A comma-separated list of Resource Manager tags to apply to the
        interconnect.

     --stack-type=STACK_TYPE
        Stack type of the protocol(s) enabled on this interconnect attachment.
        STACK_TYPE must be one of:

         IPV4_IPV6
            Both IPv4 and IPv6 protocols are enabled on this attachment.
         IPV4_ONLY
            Only IPv4 protocol is enabled on this attachment.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute interconnects attachments partner create

        $ gcloud beta compute interconnects attachments partner create
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud compute interconnects attachments partner create NAME_ID \
    --edge-availability-domain=any \
    --router=ROUTER
```

### gcloud compute interconnects attachments partner update

```text
NAME
    gcloud compute interconnects attachments partner update - update a Compute
        Engine partner interconnect attachment

SYNOPSIS
    gcloud compute interconnects attachments partner update NAME
        [--candidate-cloud-router-ipv6-address=CANDIDATE_CLOUD_ROUTER_IPV6_ADDRESS]
        [--candidate-customer-router-ipv6-address=CANDIDATE_CUSTOMER_ROUTER_IPV6_ADDRESS]
        [--description=DESCRIPTION] [--enable-admin] [--mtu=MTU]
        [--region=REGION] [--stack-type=STACK_TYPE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute interconnects attachments partner update is used to update
    partner interconnect attachments. A partner interconnect attachment binds
    the underlying connectivity of a provider's Interconnect to a path into and
    out of the customer's cloud network.

POSITIONAL ARGUMENTS
     NAME
        Name of the interconnect attachment to patch.

FLAGS
     --candidate-cloud-router-ipv6-address=CANDIDATE_CLOUD_ROUTER_IPV6_ADDRESS
        Single IPv6 address + prefix length to be configured on the cloud
        router interface for this interconnect attachment. Example:
        2001:db8::1/125

     --candidate-customer-router-ipv6-address=CANDIDATE_CUSTOMER_ROUTER_IPV6_ADDRESS
        Single IPv6 address + prefix length to be configured on the customer
        router interface for this interconnect attachment. Example:
        2001:db8::2/125

     --description=DESCRIPTION
        Human-readable plain-text description of attachment.

     --enable-admin
        Administrative status of the interconnect attachment. When this is
        enabled, the attachment is operational and will carry traffic. Use
        --no-enable-admin to disable it.

     --mtu=MTU
        Maximum transmission unit (MTU) is the size of the largest IP packet
        passing through this interconnect attachment. Must be one of 1440,
        1460, 1500, or 8896. If not specified, the value will default to 1440.

     --region=REGION
        Region of the interconnect attachment to patch. If not specified, you
        might be prompted to select a region (interactive mode only).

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
        Stack type of the protocol(s) enabled on this interconnect attachment.
        STACK_TYPE must be one of:

         IPV4_IPV6
            Both IPv4 and IPv6 protocols are enabled on this attachment.
         IPV4_ONLY
            Only IPv4 protocol is enabled on this attachment.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute interconnects attachments partner update

        $ gcloud beta compute interconnects attachments partner update
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; it also passes `--candidate-cloud-router-ipv6-address=CANDIDATE_CLOUD_ROUTER_IPV6_ADDRESS`, the first update flag in the SYNOPSIS that takes a single value, as the field to change; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud compute interconnects attachments partner update NAME_ID \
    --candidate-cloud-router-ipv6-address=CANDIDATE_CLOUD_ROUTER_IPV6_ADDRESS
```

### gcloud beta compute interconnects attachments partner create

```text
NAME
    gcloud beta compute interconnects attachments partner create - create a
        Compute Engine partner interconnect attachment

SYNOPSIS
    gcloud beta compute interconnects attachments partner create NAME
        --edge-availability-domain=AVAILABILITY_DOMAIN --router=ROUTER
        [--candidate-cloud-router-ip-address=CANDIDATE_CLOUD_ROUTER_IP_ADDRESS]
        [--candidate-cloud-router-ipv6-address=CANDIDATE_CLOUD_ROUTER_IPV6_ADDRESS]
        [--candidate-customer-router-ip-address=CANDIDATE_CUSTOMER_ROUTER_IP_ADDRESS]
        [--candidate-customer-router-ipv6-address=CANDIDATE_CUSTOMER_ROUTER_IPV6_ADDRESS]
        [--description=DESCRIPTION] [--enable-admin] [--encryption=ENCRYPTION]
        [--ipsec-internal-addresses=[ADDRESSES]] [--mtu=MTU] [--region=REGION]
        [--resource-manager-tags=[KEY=VALUE,...]] [--stack-type=STACK_TYPE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute interconnects attachments partner update

```text
NAME
    gcloud beta compute interconnects attachments partner update - update a
        Compute Engine partner interconnect attachment

SYNOPSIS
    gcloud beta compute interconnects attachments partner update NAME
        [--candidate-cloud-router-ipv6-address=CANDIDATE_CLOUD_ROUTER_IPV6_ADDRESS]
        [--candidate-customer-router-ipv6-address=CANDIDATE_CUSTOMER_ROUTER_IPV6_ADDRESS]
        [--description=DESCRIPTION] [--enable-admin] [--mtu=MTU]
        [--region=REGION] [--stack-type=STACK_TYPE]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute interconnects attachments partner create

```text
NAME
    gcloud alpha compute interconnects attachments partner create - create a
        Compute Engine partner interconnect attachment

SYNOPSIS
    gcloud alpha compute interconnects attachments partner create NAME
        --edge-availability-domain=AVAILABILITY_DOMAIN --router=ROUTER
        [--candidate-cloud-router-ip-address=CANDIDATE_CLOUD_ROUTER_IP_ADDRESS]
        [--candidate-cloud-router-ipv6-address=CANDIDATE_CLOUD_ROUTER_IPV6_ADDRESS]
        [--candidate-customer-router-ip-address=CANDIDATE_CUSTOMER_ROUTER_IP_ADDRESS]
        [--candidate-customer-router-ipv6-address=CANDIDATE_CUSTOMER_ROUTER_IPV6_ADDRESS]
        [--description=DESCRIPTION] [--dry-run] [--enable-admin]
        [--encryption=ENCRYPTION] [--ipsec-internal-addresses=[ADDRESSES]]
        [--mtu=MTU] [--region=REGION] [--resource-manager-tags=[KEY=VALUE,...]]
        [--stack-type=STACK_TYPE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute interconnects attachments partner update

```text
NAME
    gcloud alpha compute interconnects attachments partner update - update a
        Compute Engine partner interconnect attachment

SYNOPSIS
    gcloud alpha compute interconnects attachments partner update NAME
        [--candidate-cloud-router-ipv6-address=CANDIDATE_CLOUD_ROUTER_IPV6_ADDRESS]
        [--candidate-customer-router-ipv6-address=CANDIDATE_CUSTOMER_ROUTER_IPV6_ADDRESS]
        [--description=DESCRIPTION] [--enable-admin] [--mtu=MTU]
        [--region=REGION] [--stack-type=STACK_TYPE]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute interconnects attachments partner create` | `NAME` | POSITIONAL ARGUMENTS | Name of the interconnect attachment to create. |
| `gcloud compute interconnects attachments partner create` | `--edge-availability-domain=AVAILABILITY_DOMAIN` | REQUIRED FLAGS | Desired edge availability domain for this attachment: availability-domain-1, availability-domain-2, any. |
| `gcloud compute interconnects attachments partner create` | `--router=ROUTER` | REQUIRED FLAGS | Google Cloud Router to use for dynamic routing. |
| `gcloud compute interconnects attachments partner create` | `--candidate-cloud-router-ip-address=CANDIDATE_CLOUD_ROUTER_IP_ADDRESS` | OPTIONAL FLAGS | Single IPv4 address + prefix length to be configured on the cloud router interface for this interconnect attachment. |
| `gcloud compute interconnects attachments partner create` | `--candidate-cloud-router-ipv6-address=CANDIDATE_CLOUD_ROUTER_IPV6_ADDRESS` | OPTIONAL FLAGS | Single IPv6 address + prefix length to be configured on the cloud router interface for this interconnect attachment. |
| `gcloud compute interconnects attachments partner create` | `--candidate-customer-router-ip-address=CANDIDATE_CUSTOMER_ROUTER_IP_ADDRESS` | OPTIONAL FLAGS | Single IPv4 address + prefix length to be configured on the customer router interface for this interconnect attachment. |
| `gcloud compute interconnects attachments partner create` | `--candidate-customer-router-ipv6-address=CANDIDATE_CUSTOMER_ROUTER_IPV6_ADDRESS` | OPTIONAL FLAGS | Single IPv6 address + prefix length to be configured on the customer router interface for this interconnect attachment. |
| `gcloud compute interconnects attachments partner create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Human-readable plain-text description of attachment. |
| `gcloud compute interconnects attachments partner create` | `--enable-admin` | OPTIONAL FLAGS | Administrative status of the interconnect attachment. |
| `gcloud compute interconnects attachments partner create` | `--encryption=ENCRYPTION` | OPTIONAL FLAGS | Indicates the user-supplied encryption option for this interconnect attachment (VLAN attachment). |
| `gcloud compute interconnects attachments partner create` | `--ipsec-internal-addresses=[ADDRESSES]` | OPTIONAL FLAGS | List of IP address range names that have been reserved for the interconnect attachment (VLAN attachment). |
| `gcloud compute interconnects attachments partner create` | `--mtu=MTU` | OPTIONAL FLAGS | Maximum transmission unit (MTU) is the size of the largest IP packet passing through this interconnect attachment. |
| `gcloud compute interconnects attachments partner create` | `--region=REGION` | OPTIONAL FLAGS | Region of the interconnect attachment to create. |
| `gcloud compute interconnects attachments partner create` | `--resource-manager-tags=[KEY=VALUE,...]` | OPTIONAL FLAGS | A comma-separated list of Resource Manager tags to apply to the interconnect. |
| `gcloud compute interconnects attachments partner create` | `--stack-type=STACK_TYPE` | OPTIONAL FLAGS | Stack type of the protocol(s) enabled on this interconnect attachment. |
| `gcloud compute interconnects attachments partner update` | `NAME` | POSITIONAL ARGUMENTS | Name of the interconnect attachment to patch. |
| `gcloud compute interconnects attachments partner update` | `--candidate-cloud-router-ipv6-address=CANDIDATE_CLOUD_ROUTER_IPV6_ADDRESS` | FLAGS | Single IPv6 address + prefix length to be configured on the cloud router interface for this interconnect attachment. |
| `gcloud compute interconnects attachments partner update` | `--candidate-customer-router-ipv6-address=CANDIDATE_CUSTOMER_ROUTER_IPV6_ADDRESS` | FLAGS | Single IPv6 address + prefix length to be configured on the customer router interface for this interconnect attachment. |
| `gcloud compute interconnects attachments partner update` | `--description=DESCRIPTION` | FLAGS | Human-readable plain-text description of attachment. |
| `gcloud compute interconnects attachments partner update` | `--enable-admin` | FLAGS | Administrative status of the interconnect attachment. |
| `gcloud compute interconnects attachments partner update` | `--mtu=MTU` | FLAGS | Maximum transmission unit (MTU) is the size of the largest IP packet passing through this interconnect attachment. |
| `gcloud compute interconnects attachments partner update` | `--region=REGION` | FLAGS | Region of the interconnect attachment to patch. |
| `gcloud compute interconnects attachments partner update` | `--stack-type=STACK_TYPE` | FLAGS | Stack type of the protocol(s) enabled on this interconnect attachment. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud compute interconnects attachments partner create` / `gcloud compute interconnects attachments partner update` have no EXAMPLES in any release track on this page; this page adds a minimal example after each help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values); optional arguments are left out. Before running `gcloud compute interconnects attachments partner create` / `gcloud compute interconnects attachments partner update`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change. The minimal example of `gcloud compute interconnects attachments partner update` also passes `--candidate-cloud-router-ipv6-address=CANDIDATE_CLOUD_ROUTER_IPV6_ADDRESS`, the first update flag in the SYNOPSIS that takes a single value, as the field to change; use the update flags on this page for other fields.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/interconnects/attachments/partner (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
