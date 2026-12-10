---
source: https://docs.cloud.google.com/sdk/gcloud/reference/storage/buckets/get-iam-policy
---

# gcloud storage buckets get-iam-policy

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud storage buckets get-iam-policy

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud storage buckets get-iam-policy - get the IAM policy for a bucket

SYNOPSIS
    gcloud storage buckets get-iam-policy URL [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get the IAM policy for a bucket. For more information, see Cloud Identity
    and Access Management
    (https://cloud.google.com/storage/docs/access-control/iam).

EXAMPLES
    To get the IAM policy for BUCKET:

        $ gcloud storage buckets get-iam-policy gs://BUCKET \
            --project=PROJECT_ID

    To output the IAM policy for BUCKET to a file:

        $ gcloud storage buckets get-iam-policy gs://BUCKET \
            --project=PROJECT_ID > policy.txt

POSITIONAL ARGUMENTS
     URL
        Request IAM policy for this bucket.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha storage buckets get-iam-policy
```

### gcloud alpha storage buckets get-iam-policy

```text
NAME
    gcloud alpha storage buckets get-iam-policy - get the IAM policy for a
        bucket

SYNOPSIS
    gcloud alpha storage buckets get-iam-policy URL [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud storage buckets get-iam-policy` | `URL` | POSITIONAL ARGUMENTS | Request IAM policy for this bucket. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (IAM policy examples): the `get-iam-policy` examples in `gcloud help` pass a short resource ID without `--project`, so the command depends on the `core/project` property and the gcloud account; the examples here add `--project=PROJECT_ID` (quota and billing), but bucket names are global across projects and `--project` does not limit which existing bucket `gs://BUCKET` refers to, so confirm the bucket name and the project that owns it before running; the examples here add `--project=PROJECT_ID` (replace it with your project).
- Text taken verbatim (except the IAM policy examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the IAM policy examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/storage/buckets/get-iam-policy (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
