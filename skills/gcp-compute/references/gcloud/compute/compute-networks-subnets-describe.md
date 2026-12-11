---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/networks/subnets/describe
---

# gcloud compute networks subnets describe

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute networks subnets describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute networks subnets describe - describe a Compute Engine
        subnetwork

SYNOPSIS
    gcloud compute networks subnets describe NAME [--region=REGION]
        [--view=VIEW] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute networks subnets describe displays all data associated with
    a Compute Engine subnetwork.

EXAMPLES
    To display all data associated with subnetwork subnet-1, run:

        $ gcloud compute networks subnets describe subnet-1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the subnetwork to describe.

FLAGS
     --region=REGION
        Region of the subnetwork to describe. If not specified, you might be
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

     --view=VIEW
        Specifies the information to include in the output. VIEW must be (only
        one value is supported):

         WITH_UTILIZATION
            Output includes the IP address utilization data of all subnetwork
            ranges, showing total allocated and free IPv4 and IPv6 IP
            addresses.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute networks subnets describe

        $ gcloud beta compute networks subnets describe
```

### gcloud beta compute networks subnets describe

```text
NAME
    gcloud beta compute networks subnets describe - describe a Compute Engine
        subnetwork

SYNOPSIS
    gcloud beta compute networks subnets describe NAME [--region=REGION]
        [--view=VIEW] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute networks subnets describe

```text
NAME
    gcloud alpha compute networks subnets describe - describe a Compute Engine
        subnetwork

SYNOPSIS
    gcloud alpha compute networks subnets describe NAME [--region=REGION]
        [--view=VIEW] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute networks subnets describe` | `NAME` | POSITIONAL ARGUMENTS | Name of the subnetwork to describe. |
| `gcloud compute networks subnets describe` | `--region=REGION` | FLAGS | Region of the subnetwork to describe. |
| `gcloud compute networks subnets describe` | `--view=VIEW` | FLAGS | Specifies the information to include in the output. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/networks/subnets/describe (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
