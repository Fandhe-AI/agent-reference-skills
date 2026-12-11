---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/iap/tcp/remove-iam-policy-binding
---

# gcloud iap tcp remove-iam-policy-binding

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta iap tcp remove-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`) and use placeholders for principals on real email domains; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta iap tcp remove-iam-policy-binding - remove IAM policy binding
        from an IAP TCP IAM resource

SYNOPSIS
    gcloud beta iap tcp remove-iam-policy-binding --member=PRINCIPAL
        --role=ROLE
        [--all | --condition=[KEY=VALUE,...]
          | --condition-from-file=PATH_TO_FILE]
        [--region=REGION --resource-type=RESOURCE_TYPE --instance=INSTANCE
          | --service=SERVICE] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    See $ gcloud beta iap tcp get-iam-policy for examples of how to specify an
    IAP TCP IAM resource.

    To remove an IAM policy binding for the role of
    'roles/iap.tunnelResourceAccessor' for the user 'PRINCIPAL_EMAIL' to
    all the Cloud Run services located in the project, run:

        $ gcloud beta iap tcp remove-iam-policy-binding \
            --member='user:PRINCIPAL_EMAIL' \
            --role='roles/iap.tunnelResourceAccessor' \
            --resource-type=cloud-run \
            --project=PROJECT_ID

    To remove an IAM policy binding for the role of
    'roles/iap.tunnelResourceAccessor' for the user 'PRINCIPAL_EMAIL' to
    all the Cloud Run services located in the region 'us-west1', run:

        $ gcloud beta iap tcp remove-iam-policy-binding \
            --member='user:PRINCIPAL_EMAIL' \
            --role='roles/iap.tunnelResourceAccessor' \
            --resource-type=cloud-run --region=us-west1 \
            --project=PROJECT_ID

    To remove an IAM policy binding for the role of
    'roles/iap.tunnelResourceAccessor' for the user 'PRINCIPAL_EMAIL' to
    the Cloud Run service 'test-service' located in the region 'us-west1', run:

        $ gcloud beta iap tcp remove-iam-policy-binding \
            --member='user:PRINCIPAL_EMAIL' \
            --role='roles/iap.tunnelResourceAccessor' \
            --resource-type=cloud-run --service=test-service \
            --region=us-west1 \
            --project=PROJECT_ID

    To remove all IAM policy bindings with a condition of
    expression='request.time < timestamp("2025-01-01T00:00:00Z")',
    title='expires_end_of_2024', and description='Expires at midnight on
    2024-12-31' for the role of 'roles/iap.tunnelResourceAccessor' for the user
    'PRINCIPAL_EMAIL' to the Cloud Run service 'test-service' located in
    the region 'us-west1', run:

        $ gcloud beta iap tcp remove-iam-policy-binding \
            --member='user:PRINCIPAL_EMAIL' \
            --role='roles/iap.tunnelResourceAccessor' \
            --resource-type=cloud-run --service=test-service \
            --region=us-west1 \
            --condition='expression=request.time <
         timestamp("2025-01-01T00:00:00Z"),title=expires_end_of_2024,description=Expires at midnight on 2024-12-31' \
            --project=PROJECT_ID
```

### gcloud alpha iap tcp remove-iam-policy-binding

```text
NAME
    gcloud alpha iap tcp remove-iam-policy-binding - remove IAM policy binding
        from an IAP TCP IAM resource

SYNOPSIS
    gcloud alpha iap tcp remove-iam-policy-binding --member=PRINCIPAL
        --role=ROLE
        [--all | --condition=[KEY=VALUE,...]
          | --condition-from-file=PATH_TO_FILE]
        [--region=REGION --resource-type=RESOURCE_TYPE --instance=INSTANCE
          | --service=SERVICE] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta iap tcp remove-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to remove the binding for. |
| `gcloud beta iap tcp remove-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | The role to remove the principal from. |
| `gcloud beta iap tcp remove-iam-policy-binding` | `--all` | OPTIONAL FLAGS | Remove all bindings with this role and principal, irrespective of any conditions. |
| `gcloud beta iap tcp remove-iam-policy-binding` | `--condition=[KEY=VALUE,...]` | OPTIONAL FLAGS | The condition of the binding that you want to remove. |
| `gcloud beta iap tcp remove-iam-policy-binding` | `--condition-from-file=PATH_TO_FILE` | OPTIONAL FLAGS | Path to a local JSON or YAML file that defines the condition. |
| `gcloud beta iap tcp remove-iam-policy-binding` | `--region=REGION` | OPTIONAL FLAGS | Region name. |
| `gcloud beta iap tcp remove-iam-policy-binding` | `--resource-type=RESOURCE_TYPE` | OPTIONAL FLAGS | Resource type of the IAP resource. |
| `gcloud beta iap tcp remove-iam-policy-binding` | `--instance=INSTANCE` | OPTIONAL FLAGS | Instance ID. |
| `gcloud beta iap tcp remove-iam-policy-binding` | `--service=SERVICE` | OPTIONAL FLAGS | Service name. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (IAM policy examples): the `remove-iam-policy-binding` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and a same-named resource in another project could get the binding changed; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (IAM policy examples): the IAM examples in `gcloud help` use `test-user@gmail.com`, an address on a real email domain rather than a reserved example domain, so running them unchanged `remove-iam-policy-binding` would remove a matching existing binding, revoking the account's access; the examples here use `PRINCIPAL_EMAIL` for `test-user@gmail.com` (replace it with the principal you have approval to change).
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/iap/tcp/remove-iam-policy-binding (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
