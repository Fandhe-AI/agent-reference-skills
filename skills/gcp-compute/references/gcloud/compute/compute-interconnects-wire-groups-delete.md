---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/interconnects/wire-groups/delete
---

# gcloud compute interconnects wire-groups delete

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute interconnects wire-groups delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute interconnects wire-groups delete - delete Compute Engine
        wire groups

SYNOPSIS
    gcloud compute interconnects wire-groups delete NAME [NAME ...]
        --cross-site-network=CROSS_SITE_NETWORK [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute interconnects wire-groups delete is used to delete wire
    groups.

    For an example, refer to the EXAMPLES section below.

EXAMPLES
    To delete a wire group, run:

        $ gcloud compute interconnects wire-groups delete example-wg \
            --cross-site-network=example-csn \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME [NAME ...]
        Names of the wire groups to delete.

REQUIRED FLAGS
     --cross-site-network=CROSS_SITE_NETWORK
        Name of the crossSiteNetwork to operate on.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute interconnects wire-groups delete

        $ gcloud beta compute interconnects wire-groups delete
```

### gcloud beta compute interconnects wire-groups delete

```text
NAME
    gcloud beta compute interconnects wire-groups delete - delete Compute
        Engine wire groups

SYNOPSIS
    gcloud beta compute interconnects wire-groups delete NAME [NAME ...]
        --cross-site-network=CROSS_SITE_NETWORK [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute interconnects wire-groups delete

```text
NAME
    gcloud alpha compute interconnects wire-groups delete - delete Compute
        Engine wire groups

SYNOPSIS
    gcloud alpha compute interconnects wire-groups delete NAME [NAME ...]
        --cross-site-network=CROSS_SITE_NETWORK [GCLOUD_WIDE_FLAG ...]
```

## Notes

- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/interconnects/wire-groups/delete (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
