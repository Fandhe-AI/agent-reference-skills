---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/routers/get-route-policy
---

# gcloud compute routers get-route-policy

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute routers get-route-policy

```text
NAME
    gcloud compute routers get-route-policy - get a route policy from a Compute
        Engine router

SYNOPSIS
    gcloud compute routers get-route-policy NAME --policy-name=POLICY_NAME
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute routers get-route-policy gets a route policy from a Compute
    Engine router.

EXAMPLES
    To get a route policy my-policy from a router my-router in region
    us-central1, run:

        $ gcloud compute routers get-route-policy my-router \
            --region=us-central1 --policy-name=my-policy

POSITIONAL ARGUMENTS
     NAME
        Name of the router to get.

REQUIRED FLAGS
     --policy-name=POLICY_NAME
        Name of the route policy to get.

OPTIONAL FLAGS
     --region=REGION
        Region of the router to get. If not specified, you might be prompted to
        select a region (interactive mode only).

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

        $ gcloud alpha compute routers get-route-policy

        $ gcloud beta compute routers get-route-policy
```

### gcloud beta compute routers get-route-policy

```text
NAME
    gcloud beta compute routers get-route-policy - get a route policy from a
        Compute Engine router

SYNOPSIS
    gcloud beta compute routers get-route-policy NAME --policy-name=POLICY_NAME
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute routers get-route-policy

```text
NAME
    gcloud alpha compute routers get-route-policy - get a route policy from a
        Compute Engine router

SYNOPSIS
    gcloud alpha compute routers get-route-policy NAME
        --policy-name=POLICY_NAME [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute routers get-route-policy` | `NAME` | POSITIONAL ARGUMENTS | Name of the router to get. |
| `gcloud compute routers get-route-policy` | `--policy-name=POLICY_NAME` | REQUIRED FLAGS | Name of the route policy to get. |
| `gcloud compute routers get-route-policy` | `--region=REGION` | OPTIONAL FLAGS | Region of the router to get. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/routers/get-route-policy (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
