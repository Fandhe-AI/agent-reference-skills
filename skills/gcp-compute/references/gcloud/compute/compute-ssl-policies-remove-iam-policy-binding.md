---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/compute/ssl-policies/remove-iam-policy-binding
---

# gcloud compute ssl-policies remove-iam-policy-binding

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta compute ssl-policies remove-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains and name the existing resources with placeholders (`SSL_POLICY_ID`), also in their descriptions; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta compute ssl-policies remove-iam-policy-binding - remove an IAM
        policy binding from a Compute Engine SSL policy

SYNOPSIS
    gcloud beta compute ssl-policies remove-iam-policy-binding SSL_POLICY
        --member=PRINCIPAL --role=ROLE [--global | --region=REGION]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To remove an IAM policy binding for the role of
    'roles/compute.loadBalancerServiceUser' for the user 'PRINCIPAL_EMAIL'
    with SSL policy 'SSL_POLICY_ID' and region 'REGION', run:

        $ gcloud beta compute ssl-policies remove-iam-policy-binding \
          SSL_POLICY_ID --region=REGION \
          --member='user:PRINCIPAL_EMAIL' \
          --role='roles/compute.loadBalancerServiceUser' \
          --project=PROJECT_ID

    To remove an IAM policy binding for the role of
    'roles/compute.loadBalancerServiceUser' for the user 'PRINCIPAL_EMAIL'
    with global SSL policy 'SSL_POLICY_ID', run either of the following:

        $ gcloud beta compute ssl-policies remove-iam-policy-binding \
          SSL_POLICY_ID --global --member='user:PRINCIPAL_EMAIL' \
          --role='roles/compute.loadBalancerServiceUser' \
          --project=PROJECT_ID

        $ gcloud beta compute ssl-policies remove-iam-policy-binding \
          SSL_POLICY_ID --member='user:PRINCIPAL_EMAIL' \
          --role='roles/compute.loadBalancerServiceUser' \
          --project=PROJECT_ID

    See https://cloud.google.com/iam/docs/managing-policies for details of
    policy role and member types.
```

### gcloud alpha compute ssl-policies remove-iam-policy-binding

```text
NAME
    gcloud alpha compute ssl-policies remove-iam-policy-binding - remove an IAM
        policy binding from a Compute Engine SSL policy

SYNOPSIS
    gcloud alpha compute ssl-policies remove-iam-policy-binding SSL_POLICY
        --member=PRINCIPAL --role=ROLE [--global | --region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta compute ssl-policies remove-iam-policy-binding` | `SSL_POLICY` | POSITIONAL ARGUMENTS | Name of the SSL policy to operate on. |
| `gcloud beta compute ssl-policies remove-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to remove the binding for. |
| `gcloud beta compute ssl-policies remove-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | The role to remove the principal from. |
| `gcloud beta compute ssl-policies remove-iam-policy-binding` | `--global` | OPTIONAL FLAGS | If set, the SSL policy is global. |
| `gcloud beta compute ssl-policies remove-iam-policy-binding` | `--region=REGION` | OPTIONAL FLAGS | Region of the SSL policy to operate on. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (IAM policy examples): the `remove-iam-policy-binding` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and a same-named resource in another project could get the binding changed; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name). Existing resources that these examples name with fixed names (such as `my-auth-provider`) are written as placeholders (`SSL_POLICY_ID`), also in their descriptions.
- Corrected from the official docs (IAM policy examples): the IAM examples in `gcloud help` use `test-user@gmail.com`, an address on a real email domain rather than a reserved example domain, so running them unchanged `remove-iam-policy-binding` would remove a matching existing binding, revoking the account's access; the examples here use `PRINCIPAL_EMAIL` for `test-user@gmail.com` (replace it with the principal you have approval to change).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the IAM policy examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the IAM policy examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the IAM policy examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/compute/ssl-policies/remove-iam-policy-binding (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
