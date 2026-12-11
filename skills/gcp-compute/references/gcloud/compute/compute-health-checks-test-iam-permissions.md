---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/health-checks/test-iam-permissions
---

# gcloud compute health-checks test-iam-permissions

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute health-checks test-iam-permissions

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute health-checks test-iam-permissions - test IAM permissions
        for a Compute Engine health check

SYNOPSIS
    gcloud compute health-checks test-iam-permissions NAME
        --permissions=[PERMISSION,...] [--global | --region=REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute health-checks test-iam-permissions tests the IAM permissions
    that a caller has on a Compute Engine health check.

    Note: This operation is designed to be used for building permission-aware
    UIs and command-line tools, not for authorization checking. This operation
    may "fail open" without warning.

EXAMPLES
    To test if the caller has compute.healthChecks.getIamPolicy permission on a
    health check my-health-check, run:

        $ gcloud compute health-checks test-iam-permissions \
            my-health-check --permissions=compute.healthChecks.getIamPolicy \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the health check to test IAM permissions for.

REQUIRED FLAGS
     --permissions=[PERMISSION,...]
        The set of permissions to check for the resource.

OPTIONAL FLAGS
     At most one of these can be specified:

       --global
          If set, the health check is global.

       --region=REGION
          Region of the health check to test IAM permissions for. If not
          specified, you might be prompted to select a region (interactive mode
          only).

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

        $ gcloud alpha compute health-checks test-iam-permissions

        $ gcloud beta compute health-checks test-iam-permissions
```

### gcloud beta compute health-checks test-iam-permissions

```text
NAME
    gcloud beta compute health-checks test-iam-permissions - test IAM
        permissions for a Compute Engine health check

SYNOPSIS
    gcloud beta compute health-checks test-iam-permissions NAME
        --permissions=[PERMISSION,...] [--global | --region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute health-checks test-iam-permissions

```text
NAME
    gcloud alpha compute health-checks test-iam-permissions - test IAM
        permissions for a Compute Engine health check

SYNOPSIS
    gcloud alpha compute health-checks test-iam-permissions NAME
        --permissions=[PERMISSION,...] [--global | --region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute health-checks test-iam-permissions` | `NAME` | POSITIONAL ARGUMENTS | Name of the health check to test IAM permissions for. |
| `gcloud compute health-checks test-iam-permissions` | `--permissions=[PERMISSION,...]` | REQUIRED FLAGS | The set of permissions to check for the resource. |
| `gcloud compute health-checks test-iam-permissions` | `--global` | OPTIONAL FLAGS | If set, the health check is global. |
| `gcloud compute health-checks test-iam-permissions` | `--region=REGION` | OPTIONAL FLAGS | Region of the health check to test IAM permissions for. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (IAM policy examples): the `test-iam-permissions` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Text taken verbatim (except the IAM policy examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the IAM policy examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/health-checks/test-iam-permissions (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
