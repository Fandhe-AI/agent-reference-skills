---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/compute/ssl-policies/test-iam-permissions
---

# gcloud compute ssl-policies test-iam-permissions

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta compute ssl-policies test-iam-permissions

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta compute ssl-policies test-iam-permissions - test IAM
        permissions for a Compute Engine SSL policy

SYNOPSIS
    gcloud beta compute ssl-policies test-iam-permissions SSL_POLICY
        --permissions=[PERMISSION,...] [--global | --region=REGION]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To test if the caller has the compute.sslPolicies.list permission on the
    regional SSL policy my-ssl-policy in region us-central1, run:

        $ gcloud beta compute ssl-policies test-iam-permissions \
            my-ssl-policy --region=us-central1 \
            --permissions=compute.sslPolicies.list \
            --project=PROJECT_ID

    To test if the caller has the compute.sslPolicies.list permission on the
    global SSL policy my-ssl-policy, run:

        $ gcloud beta compute ssl-policies test-iam-permissions \
            my-ssl-policy --global --permissions=compute.sslPolicies.list \
            --project=PROJECT_ID
```

### gcloud alpha compute ssl-policies test-iam-permissions

```text
NAME
    gcloud alpha compute ssl-policies test-iam-permissions - test IAM
        permissions for a Compute Engine SSL policy

SYNOPSIS
    gcloud alpha compute ssl-policies test-iam-permissions SSL_POLICY
        --permissions=[PERMISSION,...] [--global | --region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta compute ssl-policies test-iam-permissions` | `SSL_POLICY` | POSITIONAL ARGUMENTS | Name of the SSL policy to test-iam-permissions. |
| `gcloud beta compute ssl-policies test-iam-permissions` | `--permissions=[PERMISSION,...]` | REQUIRED FLAGS | The set of permissions to check for the resource. |
| `gcloud beta compute ssl-policies test-iam-permissions` | `--global` | OPTIONAL FLAGS | If set, the SSL policy is global. |
| `gcloud beta compute ssl-policies test-iam-permissions` | `--region=REGION` | OPTIONAL FLAGS | Region of the SSL policy to test-iam-permissions. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (IAM policy examples): the `test-iam-permissions` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the IAM policy examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the IAM policy examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the IAM policy examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/compute/ssl-policies/test-iam-permissions (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
