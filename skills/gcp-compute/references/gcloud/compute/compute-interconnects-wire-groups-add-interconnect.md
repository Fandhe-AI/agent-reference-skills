---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/interconnects/wire-groups/add-interconnect
---

# gcloud compute interconnects wire-groups add-interconnect

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute interconnects wire-groups add-interconnect

Adapted (not in the official docs): in this help text, the `add-interconnect` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute interconnects wire-groups add-interconnect - add
        interconnect to a Compute Engine wire group

SYNOPSIS
    gcloud compute interconnects wire-groups add-interconnect NAME
        --cross-site-network=CROSS_SITE_NETWORK --endpoint-label=ENDPOINT_LABEL
        --interconnect=INTERCONNECT --interconnect-label=INTERCONNECT_LABEL
        --vlan-tags=VLAN_TAGS [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute interconnects wire-groups add-interconnect is used to add
    interconnects to a wire group.

    For an example, refer to the EXAMPLES section below.

EXAMPLES
    To add an interconnect to a wire group, run:

        $ gcloud compute interconnects wire-groups add-interconnect \
            example-wg --cross-site-network=example-csn \
            --endpoint-label=endpoint-1 \
            --interconnect-label=interconnect-1 \
            --interconnect=example-interconnect --vlan-tags=111 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the wire group to update.

REQUIRED FLAGS
     --cross-site-network=CROSS_SITE_NETWORK
        Name of the crossSiteNetwork to operate on.

     --endpoint-label=ENDPOINT_LABEL
        The endpoint label for the wire group.

     --interconnect=INTERCONNECT
        The interconnect for the wire group endpoint.

     --interconnect-label=INTERCONNECT_LABEL
        The interconnect label for the wire group endpoint.

     --vlan-tags=VLAN_TAGS
        The vlan tags for the interconnect on the wire group endpoint.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute interconnects wire-groups add-interconnect

        $ gcloud beta compute interconnects wire-groups add-interconnect
```

### gcloud beta compute interconnects wire-groups add-interconnect

```text
NAME
    gcloud beta compute interconnects wire-groups add-interconnect - add
        interconnect to a Compute Engine wire group

SYNOPSIS
    gcloud beta compute interconnects wire-groups add-interconnect NAME
        --cross-site-network=CROSS_SITE_NETWORK --endpoint-label=ENDPOINT_LABEL
        --interconnect=INTERCONNECT --interconnect-label=INTERCONNECT_LABEL
        --vlan-tags=VLAN_TAGS [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute interconnects wire-groups add-interconnect

```text
NAME
    gcloud alpha compute interconnects wire-groups add-interconnect - add
        interconnect to a Compute Engine wire group

SYNOPSIS
    gcloud alpha compute interconnects wire-groups add-interconnect NAME
        --cross-site-network=CROSS_SITE_NETWORK --endpoint-label=ENDPOINT_LABEL
        --interconnect=INTERCONNECT --interconnect-label=INTERCONNECT_LABEL
        --vlan-tags=VLAN_TAGS [GCLOUD_WIDE_FLAG ...]
```

## Notes

- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `add-interconnect` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/interconnects/wire-groups/add-interconnect (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
