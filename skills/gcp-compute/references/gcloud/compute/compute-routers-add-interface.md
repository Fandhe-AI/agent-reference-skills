---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/routers/add-interface
---

# gcloud compute routers add-interface

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute routers add-interface

Adapted (not in the official docs): in this help text, the `add-interface` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAME_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute routers add-interface - add an interface to a Compute Engine
        router

SYNOPSIS
    gcloud compute routers add-interface NAME --interface-name=INTERFACE_NAME
        (--interconnect-attachment=INTERCONNECT_ATTACHMENT
          --interconnect-attachment-region=INTERCONNECT_ATTACHMENT_REGION
          | --subnetwork=SUBNETWORK --subnetwork-region=SUBNETWORK_REGION
          | --vpn-tunnel=VPN_TUNNEL --vpn-tunnel-region=VPN_TUNNEL_REGION)
        [--ip-address=IP_ADDRESS] [--ip-version=IP_VERSION]
        [--mask-length=MASK_LENGTH] [--redundant-interface=REDUNDANT_INTERFACE]
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute routers add-interface is used to add an interface to a
    Compute Engine router.

EXAMPLES
    To add an interface named my-interface for VPN tunnel my-vpn-tunnel with IP
    address 169.254.1.1 and subnet mask length 30 to router NAME_ID in region
    us-central1, run:

        $ gcloud compute routers add-interface NAME_ID \
            --interface-name=my-interface --vpn-tunnel=my-vpn-tunnel \
            --ip-address=169.254.1.1 --mask-length=30 --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the router to update.

REQUIRED FLAGS
     --interface-name=INTERFACE_NAME
        The name of the interface being added.

     Exactly one of these must be specified:

       Interconnect Attachment

       --interconnect-attachment=INTERCONNECT_ATTACHMENT
          The interconnect attachment of the interface being added.

       --interconnect-attachment-region=INTERCONNECT_ATTACHMENT_REGION
          Region of the interconnectAttachment to operate on. If not specified
          it will be set to the region of the router. Overrides the default
          compute/region property value for this command invocation.

       Subnetwork

       --subnetwork=SUBNETWORK
          Name or URI of the subnetwork for the interface being added. Must
          belong to the same VPC network and region as the router.

       --subnetwork-region=SUBNETWORK_REGION
          Region of the subnetwork to operate on. If not specified it will be
          set to the region of the router. Overrides the default compute/region
          property value for this command invocation.

       VPN Tunnel

       --vpn-tunnel=VPN_TUNNEL
          Name or URI of the Cloud VPN tunnel associated with the router
          interface being added. The specified VPN tunnel must already exist in
          the same region as the target Cloud Router.

       --vpn-tunnel-region=VPN_TUNNEL_REGION
          Region of the vpn tunnel to operate on. If not specified it will be
          set to the region of the router. Overrides the default compute/region
          property value for this command invocation.

OPTIONAL FLAGS
     --ip-address=IP_ADDRESS
        The link local (IPv4) or ULA (IPv6) address of the router for this
        interface.

     --ip-version=IP_VERSION
        IP version of the interface. Possible values are IPV4 and IPV6.
        Defaults to IPV4. IP_VERSION must be one of:

         IPV4
            Interface with IPv4-based BGP.
         IPV6
            Interface with IPv6-based BGP.

     --mask-length=MASK_LENGTH
        The subnet mask for the IP range of the interface. The interface IP
        address and BGP peer IP address must be selected from the subnet
        defined by this range.

     --redundant-interface=REDUNDANT_INTERFACE
        The interface that is redundant to the current interface.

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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute routers add-interface

        $ gcloud beta compute routers add-interface
```

### gcloud beta compute routers add-interface

```text
NAME
    gcloud beta compute routers add-interface - add an interface to a Compute
        Engine router

SYNOPSIS
    gcloud beta compute routers add-interface NAME
        --interface-name=INTERFACE_NAME
        (--interconnect-attachment=INTERCONNECT_ATTACHMENT
          --interconnect-attachment-region=INTERCONNECT_ATTACHMENT_REGION
          | --subnetwork=SUBNETWORK --subnetwork-region=SUBNETWORK_REGION
          | --vpn-tunnel=VPN_TUNNEL --vpn-tunnel-region=VPN_TUNNEL_REGION)
        [--ip-address=IP_ADDRESS] [--ip-version=IP_VERSION]
        [--mask-length=MASK_LENGTH] [--redundant-interface=REDUNDANT_INTERFACE]
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute routers add-interface

```text
NAME
    gcloud alpha compute routers add-interface - add an interface to a Compute
        Engine router

SYNOPSIS
    gcloud alpha compute routers add-interface NAME
        --interface-name=INTERFACE_NAME
        (--interconnect-attachment=INTERCONNECT_ATTACHMENT
          --interconnect-attachment-region=INTERCONNECT_ATTACHMENT_REGION
          | --subnetwork=SUBNETWORK --subnetwork-region=SUBNETWORK_REGION
          | --vpn-tunnel=VPN_TUNNEL --vpn-tunnel-region=VPN_TUNNEL_REGION)
        [--ip-address=IP_ADDRESS] [--ip-version=IP_VERSION]
        [--mask-length=MASK_LENGTH] [--redundant-interface=REDUNDANT_INTERFACE]
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute routers add-interface` | `NAME` | POSITIONAL ARGUMENTS | Name of the router to update. |
| `gcloud compute routers add-interface` | `--interface-name=INTERFACE_NAME` | REQUIRED FLAGS | The name of the interface being added. |
| `gcloud compute routers add-interface` | `--interconnect-attachment=INTERCONNECT_ATTACHMENT` | REQUIRED FLAGS | The interconnect attachment of the interface being added. |
| `gcloud compute routers add-interface` | `--interconnect-attachment-region=INTERCONNECT_ATTACHMENT_REGION` | REQUIRED FLAGS | Region of the interconnectAttachment to operate on. |
| `gcloud compute routers add-interface` | `--subnetwork=SUBNETWORK` | REQUIRED FLAGS | Name or URI of the subnetwork for the interface being added. |
| `gcloud compute routers add-interface` | `--subnetwork-region=SUBNETWORK_REGION` | REQUIRED FLAGS | Region of the subnetwork to operate on. |
| `gcloud compute routers add-interface` | `--vpn-tunnel=VPN_TUNNEL` | REQUIRED FLAGS | Name or URI of the Cloud VPN tunnel associated with the router interface being added. |
| `gcloud compute routers add-interface` | `--vpn-tunnel-region=VPN_TUNNEL_REGION` | REQUIRED FLAGS | Region of the vpn tunnel to operate on. |
| `gcloud compute routers add-interface` | `--ip-address=IP_ADDRESS` | OPTIONAL FLAGS | The link local (IPv4) or ULA (IPv6) address of the router for this interface. |
| `gcloud compute routers add-interface` | `--ip-version=IP_VERSION` | OPTIONAL FLAGS | IP version of the interface. |
| `gcloud compute routers add-interface` | `--mask-length=MASK_LENGTH` | OPTIONAL FLAGS | The subnet mask for the IP range of the interface. |
| `gcloud compute routers add-interface` | `--redundant-interface=REDUNDANT_INTERFACE` | OPTIONAL FLAGS | The interface that is redundant to the current interface. |
| `gcloud compute routers add-interface` | `--region=REGION` | OPTIONAL FLAGS | Region of the router to update. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `add-interface` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`NAME_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/routers/add-interface (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
