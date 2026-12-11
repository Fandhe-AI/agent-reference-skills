---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/interconnects/create
---

# gcloud compute interconnects create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute interconnects create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute interconnects create - create a Compute Engine interconnect

SYNOPSIS
    gcloud compute interconnects create NAME
        --interconnect-type=INTERCONNECT_TYPE --link-type=LINK_TYPE
        --location=LOCATION --requested-link-count=REQUESTED_LINK_COUNT
        [--admin-enabled] [--customer-name=CUSTOMER_NAME]
        [--description=DESCRIPTION] [--noc-contact-email=NOC_CONTACT_EMAIL]
        [--remote-location=REMOTE_LOCATION]
        [--requested-features=[FEATURES,...]]
        [--resource-manager-tags=[KEY=VALUE,...]] [--subzone=SUBZONE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute interconnects create is used to create interconnects. An
    interconnect represents a single specific connection between Google and the
    customer.

    For an example, refer to the EXAMPLES section below.

EXAMPLES
    To create an interconnect of type DEDICATED, run:

        $ gcloud compute interconnects create example-interconnect \
            --customer-name="Example Customer Name" \
            --interconnect-type=DEDICATED \
            --link-type=LINK_TYPE_ETHERNET_10G_LR \
            --location=example-zone1-1 --requested-link-count=1 \
            --noc-contact-email=noc@example.com \
            --description="Example interconnect" \
            --project=PROJECT_ID

    To create a Cross-Cloud Interconnect, run:

        $ gcloud compute interconnects create example-cc-interconnect \
            --interconnect-type=DEDICATED \
            --link-type=LINK_TYPE_ETHERNET_10G_LR \
            --location=example-zone1-1 --requested-link-count=1 \
            --remote-location=example-remote-location \
            --noc-contact-email=noc@example.com \
            --description="Example Cross-Cloud Interconnect" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the interconnect to create.

REQUIRED FLAGS
     --interconnect-type=INTERCONNECT_TYPE
        Type of the interconnect. INTERCONNECT_TYPE must be one of:

         DEDICATED
            Dedicated private interconnect.
         PARTNER
            Partner interconnect. Only available to approved partners.

     --link-type=LINK_TYPE
        Type of the link for the interconnect. LINK_TYPE must be one of:

         LINK_TYPE_ETHERNET_100G_LR
            100Gbps Ethernet, LR Optics.
         LINK_TYPE_ETHERNET_10G_LR
            10Gbps Ethernet, LR Optics.
         LINK_TYPE_ETHERNET_400G_LR4
            400Gbps Ethernet, LR4 Optics.

     --location=LOCATION
        The location for the interconnect. The locations can be listed by using
        the gcloud compute interconnects locations list command to find the
        appropriate location to use when creating an interconnect.

     --requested-link-count=REQUESTED_LINK_COUNT
        Target number of physical links in the link bundle.

OPTIONAL FLAGS
     --admin-enabled
        Administrative status of the interconnect. If not provided on creation,
        defaults to enabled. When this is enabled, the interconnect is
        operational and will carry traffic across any functioning linked
        interconnect attachments. Use --no-admin-enabled to disable it.

     --customer-name=CUSTOMER_NAME
        Customer name to put in the Letter of Authorization as the party
        authorized to request an interconnect. This field is required for most
        interconnects, however it is prohibited when creating a Cross-Cloud
        Interconnect.

     --description=DESCRIPTION
        An optional, textual description for the interconnect.

     --noc-contact-email=NOC_CONTACT_EMAIL
        Email address to contact the customer NOC for operations and
        maintenance notifications regarding this interconnect.

     --remote-location=REMOTE_LOCATION
        The remote location for a Cross-Cloud Interconnect. The remote
        locations can be listed by using the gcloud compute interconnects
        remote-locations list command to find the appropriate remote location
        to use when creating a Cross-Cloud Interconnect.

     --requested-features=[FEATURES,...]
        List of features requested for this interconnect. FEATURES must be one
        of:

         CROSS_SITE_NETWORK
            If specified then the interconnect is created on Cross-Site Network
            capable hardware ports. This parameter can only be provided during
            interconnect INSERT and cannot be changed using interconnect PATCH.
         L2_FORWARDING
            If specified then the interconnect is created on L2 forwarding
            capable hardware ports. This parameter can only be provided during
            interconnect INSERT and cannot be changed using interconnect PATCH.
         MACSEC
            If specified then the interconnect is created on MACsec capable
            hardware ports. If not specified, the interconnect is created on
            non-MACsec capable ports first, if available. This parameter can
            only be provided during interconnect INSERT and cannot be changed
            using interconnect PATCH.

     --resource-manager-tags=[KEY=VALUE,...]
        A comma-separated list of Resource Manager tags to apply to the
        interconnect.

     --subzone=SUBZONE
        (DEPRECATED) Subzone in the LOCATION specified by the --location flag.

        The --subzone flag is deprecated and will be removed in a future
        release. SUBZONE must be one of:

         a
            Subzone a.
         b
            Subzone b.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute interconnects create

        $ gcloud beta compute interconnects create
```

### gcloud beta compute interconnects create

```text
NAME
    gcloud beta compute interconnects create - create a Compute Engine
        interconnect

SYNOPSIS
    gcloud beta compute interconnects create NAME
        --interconnect-type=INTERCONNECT_TYPE --link-type=LINK_TYPE
        --location=LOCATION --requested-link-count=REQUESTED_LINK_COUNT
        [--admin-enabled] [--customer-name=CUSTOMER_NAME]
        [--description=DESCRIPTION] [--noc-contact-email=NOC_CONTACT_EMAIL]
        [--remote-location=REMOTE_LOCATION]
        [--requested-features=[FEATURES,...]]
        [--resource-manager-tags=[KEY=VALUE,...]] [--subzone=SUBZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute interconnects create

```text
NAME
    gcloud alpha compute interconnects create - create a Compute Engine
        interconnect

SYNOPSIS
    gcloud alpha compute interconnects create NAME
        --interconnect-type=INTERCONNECT_TYPE --link-type=LINK_TYPE
        --location=LOCATION --requested-link-count=REQUESTED_LINK_COUNT
        [--admin-enabled] [--customer-name=CUSTOMER_NAME]
        [--description=DESCRIPTION] [--noc-contact-email=NOC_CONTACT_EMAIL]
        [--remote-location=REMOTE_LOCATION]
        [--requested-features=[FEATURES,...]]
        [--resource-manager-tags=[KEY=VALUE,...]] [--subzone=SUBZONE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute interconnects create` | `NAME` | POSITIONAL ARGUMENTS | Name of the interconnect to create. |
| `gcloud compute interconnects create` | `--interconnect-type=INTERCONNECT_TYPE` | REQUIRED FLAGS | Type of the interconnect. |
| `gcloud compute interconnects create` | `--link-type=LINK_TYPE` | REQUIRED FLAGS | Type of the link for the interconnect. |
| `gcloud compute interconnects create` | `--location=LOCATION` | REQUIRED FLAGS | The location for the interconnect. |
| `gcloud compute interconnects create` | `--requested-link-count=REQUESTED_LINK_COUNT` | REQUIRED FLAGS | Target number of physical links in the link bundle. |
| `gcloud compute interconnects create` | `--admin-enabled` | OPTIONAL FLAGS | Administrative status of the interconnect. |
| `gcloud compute interconnects create` | `--customer-name=CUSTOMER_NAME` | OPTIONAL FLAGS | Customer name to put in the Letter of Authorization as the party authorized to request an interconnect. |
| `gcloud compute interconnects create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | An optional, textual description for the interconnect. |
| `gcloud compute interconnects create` | `--noc-contact-email=NOC_CONTACT_EMAIL` | OPTIONAL FLAGS | Email address to contact the customer NOC for operations and maintenance notifications regarding this interconnect. |
| `gcloud compute interconnects create` | `--remote-location=REMOTE_LOCATION` | OPTIONAL FLAGS | The remote location for a Cross-Cloud Interconnect. |
| `gcloud compute interconnects create` | `--requested-features=[FEATURES,...]` | OPTIONAL FLAGS | List of features requested for this interconnect. |
| `gcloud compute interconnects create` | `--resource-manager-tags=[KEY=VALUE,...]` | OPTIONAL FLAGS | A comma-separated list of Resource Manager tags to apply to the interconnect. |
| `gcloud compute interconnects create` | `--subzone=SUBZONE` | OPTIONAL FLAGS | (DEPRECATED) Subzone in the LOCATION specified by the --location flag. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Deprecated (quoted from the 593.0.0 help; the migration target is the one the help names): `gcloud compute interconnects create --subzone`: "The --subzone flag is deprecated and will be removed in a future release.".
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/interconnects/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
