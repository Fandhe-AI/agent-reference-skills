---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/backend-buckets/remove-iam-policy-binding
---

# gcloud compute backend-buckets remove-iam-policy-binding

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute backend-buckets remove-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains and name the existing resources with placeholders (`BACKEND_BUCKET_ID`), also in their descriptions; the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute backend-buckets remove-iam-policy-binding - remove an IAM
        policy binding from a Compute Engine backend bucket

SYNOPSIS
    gcloud compute backend-buckets remove-iam-policy-binding BACKEND_BUCKET
        --member=PRINCIPAL --role=ROLE [--global | --region=REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Remove an IAM policy binding from a Compute Engine backend bucket.

EXAMPLES
    To remove an IAM policy binding for the role of
    'roles/compute.loadBalancerServiceUser' for the user 'PRINCIPAL_EMAIL'
    with backend bucket 'BACKEND_BUCKET_ID' and region 'REGION', run:

        $ gcloud compute backend-buckets remove-iam-policy-binding \
          BACKEND_BUCKET_ID --region=REGION \
          --member='user:PRINCIPAL_EMAIL' \
          --role='roles/compute.loadBalancerServiceUser' \
          --project=PROJECT_ID

    To remove an IAM policy binding for the role of
    'roles/compute.loadBalancerServiceUser' for the user 'PRINCIPAL_EMAIL'
    with globalbackend bucket 'BACKEND_BUCKET_ID', run either of the following:

        $ gcloud compute backend-buckets remove-iam-policy-binding \
          BACKEND_BUCKET_ID --global --member='user:PRINCIPAL_EMAIL' \
          --role='roles/compute.loadBalancerServiceUser' \
          --project=PROJECT_ID

        $ gcloud compute backend-buckets remove-iam-policy-binding \
          BACKEND_BUCKET_ID --member='user:PRINCIPAL_EMAIL' \
          --role='roles/compute.loadBalancerServiceUser' \
          --project=PROJECT_ID

    See https://cloud.google.com/iam/docs/managing-policies for details of
    policy role and member types.

POSITIONAL ARGUMENTS
     BACKEND_BUCKET
        ID of the backend bucket or fully qualified identifier for the backend
        bucket.

            To set the backend_bucket attribute:
            + provide the argument backend_bucket on the command line.

REQUIRED FLAGS
     --member=PRINCIPAL
        The principal to remove the binding for. Should be of the form
        user|group|serviceAccount:email or domain:domain.

        Examples: user:test-user@example.com, group:admins@example.com,
        serviceAccount:SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com, or
        domain:example.com.

        Deleted principals have an additional deleted: prefix and a ?uid=UID
        suffix, where UID is a unique identifier for the principal. Example:
        deleted:user:test-user@example.com?uid=123456789012345678901.

        Some resources also accept the following special values:
        * allUsers - Special identifier that represents anyone who is on the
          internet, with or without a Google account.
        * allAuthenticatedUsers - Special identifier that represents anyone
          who is authenticated with a Google account or a service account.

     --role=ROLE
        The role to remove the principal from.

OPTIONAL FLAGS
     At most one of these can be specified:

       --global
          If set, the backend bucket is global.

       --region=REGION
          Region of the backend bucket to operate on. Overrides the default
          compute/region property value for this command invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the compute API. The full documentation for this API can
    be found at: https://cloud.google.com/compute/

NOTES
    These variants are also available:

        $ gcloud alpha compute backend-buckets remove-iam-policy-binding

        $ gcloud beta compute backend-buckets remove-iam-policy-binding
```

### gcloud beta compute backend-buckets remove-iam-policy-binding

```text
NAME
    gcloud beta compute backend-buckets remove-iam-policy-binding - remove an
        IAM policy binding from a Compute Engine backend bucket

SYNOPSIS
    gcloud beta compute backend-buckets remove-iam-policy-binding
        BACKEND_BUCKET --member=PRINCIPAL --role=ROLE
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute backend-buckets remove-iam-policy-binding

```text
NAME
    gcloud alpha compute backend-buckets remove-iam-policy-binding - remove an
        IAM policy binding from a Compute Engine backend bucket

SYNOPSIS
    gcloud alpha compute backend-buckets remove-iam-policy-binding
        BACKEND_BUCKET --member=PRINCIPAL --role=ROLE
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute backend-buckets remove-iam-policy-binding` | `BACKEND_BUCKET` | POSITIONAL ARGUMENTS | ID of the backend bucket or fully qualified identifier for the backend bucket. |
| `gcloud compute backend-buckets remove-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to remove the binding for. |
| `gcloud compute backend-buckets remove-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | The role to remove the principal from. |
| `gcloud compute backend-buckets remove-iam-policy-binding` | `--global` | OPTIONAL FLAGS | If set, the backend bucket is global. |
| `gcloud compute backend-buckets remove-iam-policy-binding` | `--region=REGION` | OPTIONAL FLAGS | Region of the backend bucket to operate on. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (IAM policy examples): the `remove-iam-policy-binding` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and a same-named resource in another project could get the binding changed; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name). Existing resources that these examples name with fixed names (such as `my-auth-provider`) are written as placeholders (`BACKEND_BUCKET_ID`), also in their descriptions.
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `test-user@gmail.com`, `test123@example.domain.com`, `domain:example.domain.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `test-user@example.com` for `test-user@gmail.com`, `SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com` for `test123@example.domain.com`, `domain:example.com` for `domain:example.domain.com`.
- Corrected from the official docs (IAM policy examples): the IAM examples in `gcloud help` use `test-user@gmail.com`, an address on a real email domain rather than a reserved example domain, so running them unchanged `remove-iam-policy-binding` would remove a matching existing binding, revoking the account's access; the examples here use `PRINCIPAL_EMAIL` for `test-user@gmail.com` (replace it with the principal you have approval to change).
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/backend-buckets/remove-iam-policy-binding (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
