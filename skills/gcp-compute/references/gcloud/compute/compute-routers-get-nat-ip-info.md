---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/routers/get-nat-ip-info
---

# gcloud compute routers get-nat-ip-info

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute routers get-nat-ip-info

```text
NAME
    gcloud compute routers get-nat-ip-info - display NAT IP information in a
        router

SYNOPSIS
    gcloud compute routers get-nat-ip-info NAME [--nat-name=NAT_NAME]
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
        $ gcloud compute routers get-nat-ip-info

    shows a mapping of IP:[usage, mode] allocated to each NAT via the specified
    router.

EXAMPLES
    To show NAT IP information from all NATs in router 'r1' in region
    'us-central1', run:

        $ gcloud compute routers get-nat-ip-info r1 --region=us-central1

    To show NAT IP information for a specific NAT 'nat1' in router 'r1' in
    region 'us-central1', run:

        $ gcloud compute routers get-nat-ip-info r1 --region=us-central1 \
          --nat-name="nat1"

POSITIONAL ARGUMENTS
     NAME
        Name of the router to get NAT IP info.

FLAGS
     --nat-name=NAT_NAME
        The NAT name to filter out NAT IP information

     --region=REGION
        Region of the router to get NAT IP info. If not specified, you might be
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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute routers get-nat-ip-info

        $ gcloud beta compute routers get-nat-ip-info
```

### gcloud beta compute routers get-nat-ip-info

```text
NAME
    gcloud beta compute routers get-nat-ip-info - display NAT IP information in
        a router

SYNOPSIS
    gcloud beta compute routers get-nat-ip-info NAME [--nat-name=NAT_NAME]
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute routers get-nat-ip-info

```text
NAME
    gcloud alpha compute routers get-nat-ip-info - display NAT IP information
        in a router

SYNOPSIS
    gcloud alpha compute routers get-nat-ip-info NAME [--nat-name=NAT_NAME]
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute routers get-nat-ip-info` | `NAME` | POSITIONAL ARGUMENTS | Name of the router to get NAT IP info. |
| `gcloud compute routers get-nat-ip-info` | `--nat-name=NAT_NAME` | FLAGS | The NAT name to filter out NAT IP information |
| `gcloud compute routers get-nat-ip-info` | `--region=REGION` | FLAGS | Region of the router to get NAT IP info. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/routers/get-nat-ip-info (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
