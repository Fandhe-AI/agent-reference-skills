---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/firewall-policies/test-iam-permissions
---

# gcloud compute firewall-policies test-iam-permissions

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute firewall-policies test-iam-permissions

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute firewall-policies test-iam-permissions - test IAM
        permissions for a Compute Engine organization firewall policy

SYNOPSIS
    gcloud compute firewall-policies test-iam-permissions FIREWALL_POLICY
        --permissions=[PERMISSION,...] [--organization=ORGANIZATION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Returns permissions that a caller has on the specified organization
    firewall policy.

EXAMPLES
    To test if the caller has compute.firewallPolicies.get permission on the
    organization firewall policy my-policy (under organization 123456789), run:

        $ gcloud compute firewall-policies test-iam-permissions my-policy \
            --organization=123456789 \
            --permissions=compute.firewallPolicies.get

    To test if the caller has compute.firewallPolicies.get permission on the
    organization firewall policy with numeric ID 987654321, run:

        $ gcloud compute firewall-policies test-iam-permissions 987654321 \
            --permissions=compute.firewallPolicies.get \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     FIREWALL_POLICY
        Short name or ID of the firewall policy to test IAM permissions.

REQUIRED FLAGS
     --permissions=[PERMISSION,...]
        The permissions to test.

OPTIONAL FLAGS
     --organization=ORGANIZATION
        Organization ID in which the organization firewall policy is to be
        described. Must be set if FIREWALL_POLICY is short name.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute firewall-policies test-iam-permissions

        $ gcloud beta compute firewall-policies test-iam-permissions
```

### gcloud beta compute firewall-policies test-iam-permissions

```text
NAME
    gcloud beta compute firewall-policies test-iam-permissions - test IAM
        permissions for a Compute Engine organization firewall policy

SYNOPSIS
    gcloud beta compute firewall-policies test-iam-permissions FIREWALL_POLICY
        --permissions=[PERMISSION,...] [--organization=ORGANIZATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute firewall-policies test-iam-permissions

```text
NAME
    gcloud alpha compute firewall-policies test-iam-permissions - test IAM
        permissions for a Compute Engine organization firewall policy

SYNOPSIS
    gcloud alpha compute firewall-policies test-iam-permissions FIREWALL_POLICY
        --permissions=[PERMISSION,...] [--organization=ORGANIZATION]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute firewall-policies test-iam-permissions` | `FIREWALL_POLICY` | POSITIONAL ARGUMENTS | Short name or ID of the firewall policy to test IAM permissions. |
| `gcloud compute firewall-policies test-iam-permissions` | `--permissions=[PERMISSION,...]` | REQUIRED FLAGS | The permissions to test. |
| `gcloud compute firewall-policies test-iam-permissions` | `--organization=ORGANIZATION` | OPTIONAL FLAGS | Organization ID in which the organization firewall policy is to be described. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (IAM policy examples): the `test-iam-permissions` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Text taken verbatim (except the IAM policy examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the IAM policy examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/firewall-policies/test-iam-permissions (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
