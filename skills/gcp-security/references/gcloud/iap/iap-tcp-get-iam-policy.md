---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/iap/tcp/get-iam-policy
---

# gcloud iap tcp get-iam-policy

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta iap tcp get-iam-policy

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta iap tcp get-iam-policy - get IAM policy for an IAP TCP IAM
        resource

SYNOPSIS
    gcloud beta iap tcp get-iam-policy
        [--region=REGION --resource-type=RESOURCE_TYPE --instance=INSTANCE
          | --service=SERVICE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To get the IAM policy for the TCP accesses to all the Cloud Run services
    within the active project, run:

        $ gcloud beta iap tcp get-iam-policy --resource-type=cloud-run \
            --project=PROJECT_ID

    To get the IAM policy for the TCP accesses to all the Cloud Run services in
    specific region, run:

        $ gcloud beta iap tcp get-iam-policy --resource-type=cloud-run \
            --region=REGION \
            --project=PROJECT_ID

    To get the IAM policy for the TCP accesses to the specific Cloud Run
    service in specific region, run:

        $ gcloud beta iap tcp get-iam-policy --resource-type=cloud-run \
            --service=SERVICE_ID --region=REGION \
            --project=PROJECT_ID
```

### gcloud alpha iap tcp get-iam-policy

```text
NAME
    gcloud alpha iap tcp get-iam-policy - get IAM policy for an IAP TCP IAM
        resource

SYNOPSIS
    gcloud alpha iap tcp get-iam-policy
        [--region=REGION --resource-type=RESOURCE_TYPE --instance=INSTANCE
          | --service=SERVICE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta iap tcp get-iam-policy` | `--region=REGION` | FLAGS | Region name. |
| `gcloud beta iap tcp get-iam-policy` | `--resource-type=RESOURCE_TYPE` | FLAGS | Resource type of the IAP resource. |
| `gcloud beta iap tcp get-iam-policy` | `--instance=INSTANCE` | FLAGS | Instance ID. |
| `gcloud beta iap tcp get-iam-policy` | `--service=SERVICE` | FLAGS | Service name. |
| `gcloud beta iap tcp get-iam-policy` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta iap tcp get-iam-policy` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta iap tcp get-iam-policy` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta iap tcp get-iam-policy` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (IAM policy examples): the `get-iam-policy` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the IAM policy examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the IAM policy examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the IAM policy examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/iap/tcp/get-iam-policy (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
