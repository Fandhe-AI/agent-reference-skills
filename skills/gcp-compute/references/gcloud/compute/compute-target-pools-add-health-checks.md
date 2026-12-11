---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/target-pools/add-health-checks
---

# gcloud compute target-pools add-health-checks

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute target-pools add-health-checks

```text
NAME
    gcloud compute target-pools add-health-checks - add a legacy HTTP health
        check to a target pool

SYNOPSIS
    gcloud compute target-pools add-health-checks NAME
        --http-health-check=HTTP_HEALTH_CHECK [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute target-pools add-health-checks is used to add a legacy HTTP
    health check to a target pool. Legacy health checks are used to determine
    the health status of instances in the target pool. Only one health check
    can be attached to a target pool, so this command will fail if there as
    already a health check attached to the target pool. For more information on
    health checks and load balancing, see
    https://cloud.google.com/compute/docs/load-balancing-and-autoscaling/

POSITIONAL ARGUMENTS
     NAME
        The name of the target pool to which to add the health check.

REQUIRED FLAGS
     --http-health-check=HTTP_HEALTH_CHECK
        Specifies an HTTP health check object to add to the target pool.

OPTIONAL FLAGS
     --region=REGION
        Region of the target pool to add health checks to. If not specified,
        you might be prompted to select a region (interactive mode only).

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

        $ gcloud alpha compute target-pools add-health-checks

        $ gcloud beta compute target-pools add-health-checks
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud compute target-pools add-health-checks NAME_ID \
    --http-health-check=HTTP_HEALTH_CHECK
```

### gcloud beta compute target-pools add-health-checks

```text
NAME
    gcloud beta compute target-pools add-health-checks - add a legacy HTTP
        health check to a target pool

SYNOPSIS
    gcloud beta compute target-pools add-health-checks NAME
        --http-health-check=HTTP_HEALTH_CHECK [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute target-pools add-health-checks

```text
NAME
    gcloud alpha compute target-pools add-health-checks - add a legacy HTTP
        health check to a target pool

SYNOPSIS
    gcloud alpha compute target-pools add-health-checks NAME
        --http-health-check=HTTP_HEALTH_CHECK [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute target-pools add-health-checks` | `NAME` | POSITIONAL ARGUMENTS | The name of the target pool to which to add the health check. |
| `gcloud compute target-pools add-health-checks` | `--http-health-check=HTTP_HEALTH_CHECK` | REQUIRED FLAGS | Specifies an HTTP health check object to add to the target pool. |
| `gcloud compute target-pools add-health-checks` | `--region=REGION` | OPTIONAL FLAGS | Region of the target pool to add health checks to. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud compute target-pools add-health-checks` has no EXAMPLES in any release track on this page; this page adds a minimal example after its help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values); optional arguments are left out. Before running `gcloud compute target-pools add-health-checks`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/target-pools/add-health-checks (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
