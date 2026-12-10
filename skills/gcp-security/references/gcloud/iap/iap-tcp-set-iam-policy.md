---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/iap/tcp/set-iam-policy
---

# gcloud iap tcp set-iam-policy

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta iap tcp set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` examples are removed because they replace the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta iap tcp set-iam-policy - set the IAM policy for an IAP TCP IAM
        resource

SYNOPSIS
    gcloud beta iap tcp set-iam-policy POLICY_FILE
        [--region=REGION --resource-type=RESOURCE_TYPE --instance=INSTANCE
          | --service=SERVICE] [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): read-only examples in place of the removed `set-iam-policy` examples; they show the current IAM policy of the same resource and change nothing (see Notes).

```bash
gcloud beta iap tcp get-iam-policy \
    --resource-type=cloud-run \
    --project=PROJECT_ID

gcloud beta iap tcp get-iam-policy \
    --resource-type=cloud-run \
    --region=REGION \
    --project=PROJECT_ID

gcloud beta iap tcp get-iam-policy \
    --resource-type=cloud-run \
    --service=SERVICE_ID \
    --region=REGION \
    --project=PROJECT_ID
```

### gcloud alpha iap tcp set-iam-policy

```text
NAME
    gcloud alpha iap tcp set-iam-policy - set the IAM policy for an IAP TCP IAM
        resource

SYNOPSIS
    gcloud alpha iap tcp set-iam-policy POLICY_FILE
        [--region=REGION --resource-type=RESOURCE_TYPE --instance=INSTANCE
          | --service=SERVICE] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta iap tcp set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | JSON or YAML file containing the IAM policy. |
| `gcloud beta iap tcp set-iam-policy` | `--region=REGION` | FLAGS | Region name. |
| `gcloud beta iap tcp set-iam-policy` | `--resource-type=RESOURCE_TYPE` | FLAGS | Resource type of the IAP resource. |
| `gcloud beta iap tcp set-iam-policy` | `--instance=INSTANCE` | FLAGS | Instance ID. |
| `gcloud beta iap tcp set-iam-policy` | `--service=SERVICE` | FLAGS | Service name. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Removed line above).
- Text taken verbatim (except the examples marked Adapted (see the Removed line above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Removed line above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/iap/tcp/set-iam-policy (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
