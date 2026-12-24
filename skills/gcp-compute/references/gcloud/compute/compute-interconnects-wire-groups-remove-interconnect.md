---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/interconnects/wire-groups/remove-interconnect
---

# gcloud compute interconnects wire-groups remove-interconnect

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute interconnects wire-groups remove-interconnect

Adapted (not in the official docs): in this help text, the `remove-interconnect` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute interconnects wire-groups remove-interconnect - remove
        interconnect from a wire group

SYNOPSIS
    gcloud compute interconnects wire-groups remove-interconnect NAME
        --cross-site-network=CROSS_SITE_NETWORK --endpoint-label=ENDPOINT_LABEL
        --interconnect-label=INTERCONNECT_LABEL [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute interconnects wire-groups remove-interconnect is used to
    remove interconnects from a wire group endpoint.

    For an example, refer to the EXAMPLES section below.

EXAMPLES
    To remove an interconnect from a wire group endpoint, run:

        $ gcloud compute interconnects wire-groups remove-interconnect \
            example-wg --cross-site-network=example-csn \
            --endpoint-label=endpoint-1 \
            --interconnect-label=example-interconnect \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the wire group to update.

REQUIRED FLAGS
     --cross-site-network=CROSS_SITE_NETWORK
        Name of the Cross-Site Network resource that contains the wire group
        being modified. This value must be a string corresponding to a valid,
        existing Cross-Site Network in your Google Cloud project.

     --endpoint-label=ENDPOINT_LABEL
        Endpoint label of the wire group identifying the specific endpoint from
        which the interconnect is removed. This value must be specified as a
        string matching an existing endpoint label in the wire group (for
        example, endpoint-1).

     --interconnect-label=INTERCONNECT_LABEL
        The interconnect label for the wire group endpoint.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute interconnects wire-groups remove-interconnect

        $ gcloud beta compute interconnects wire-groups remove-interconnect
```

### gcloud beta compute interconnects wire-groups remove-interconnect

```text
NAME
    gcloud beta compute interconnects wire-groups remove-interconnect - remove
        interconnect from a wire group

SYNOPSIS
    gcloud beta compute interconnects wire-groups remove-interconnect NAME
        --cross-site-network=CROSS_SITE_NETWORK --endpoint-label=ENDPOINT_LABEL
        --interconnect-label=INTERCONNECT_LABEL [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute interconnects wire-groups remove-interconnect

```text
NAME
    gcloud alpha compute interconnects wire-groups remove-interconnect - remove
        interconnect from a wire group

SYNOPSIS
    gcloud alpha compute interconnects wire-groups remove-interconnect NAME
        --cross-site-network=CROSS_SITE_NETWORK --endpoint-label=ENDPOINT_LABEL
        --interconnect-label=INTERCONNECT_LABEL [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute interconnects wire-groups remove-interconnect` | `NAME` | POSITIONAL ARGUMENTS | Name of the wire group to update. |
| `gcloud compute interconnects wire-groups remove-interconnect` | `--cross-site-network=CROSS_SITE_NETWORK` | REQUIRED FLAGS | Name of the Cross-Site Network resource that contains the wire group being modified. |
| `gcloud compute interconnects wire-groups remove-interconnect` | `--endpoint-label=ENDPOINT_LABEL` | REQUIRED FLAGS | Endpoint label of the wire group identifying the specific endpoint from which the interconnect is removed. |
| `gcloud compute interconnects wire-groups remove-interconnect` | `--interconnect-label=INTERCONNECT_LABEL` | REQUIRED FLAGS | The interconnect label for the wire group endpoint. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `remove-interconnect` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/interconnects/wire-groups/remove-interconnect (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
