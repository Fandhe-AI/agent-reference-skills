---
source: https://docs.cloud.google.com/sdk/gcloud/reference/storage/buckets/set-iam-policy
---

# gcloud storage buckets set-iam-policy

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud storage buckets set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` examples are removed because they replace the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud storage buckets set-iam-policy - set the IAM policy for a bucket

SYNOPSIS
    gcloud storage buckets set-iam-policy URLS [URLS ...] POLICY_FILE
        [--continue-on-error, -c] [--etag=ETAG, -e ETAG] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Set the IAM policy for a bucket. For more information, see Cloud Identity
    and Access Management
    (https://cloud.google.com/storage/docs/access-control/iam).

POSITIONAL ARGUMENTS
     URLS [URLS ...]
        URLs for buckets to apply the IAM policy to. Can include wildcards.

     POLICY_FILE
        Path to a local JSON or YAML formatted file containing a valid policy.

        The output of the get-iam-policy command is a valid file, as is any
        JSON or YAML file conforming to the structure of a Policy
        (https://cloud.google.com/iam/reference/rest/v1/Policy).

FLAGS
     --continue-on-error, -c
        If any operations are unsuccessful, the command will exit with a
        non-zero exit status after completing the remaining operations. This
        flag takes effect only in sequential execution mode (i.e. processor and
        thread count are set to 1). Parallelism is default.

     --etag=ETAG, -e ETAG
        Custom etag to set on IAM policy. API will reject etags that do not
        match this value, making it useful as a precondition during concurrent
        operations.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha storage buckets set-iam-policy
```

Adapted (not in the official docs): read-only examples in place of the removed `set-iam-policy` examples; they show the current IAM policy of the same resource and change nothing (see Notes).

```bash
gcloud storage buckets get-iam-policy gs://BUCKET \
    --project=PROJECT_ID

gcloud storage buckets get-iam-policy gs://b* \
    --project=PROJECT_ID
```

### gcloud alpha storage buckets set-iam-policy

```text
NAME
    gcloud alpha storage buckets set-iam-policy - set the IAM policy for a
        bucket

SYNOPSIS
    gcloud alpha storage buckets set-iam-policy URLS [URLS ...] POLICY_FILE
        [--continue-on-error, -c] [--etag=ETAG, -e ETAG] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud storage buckets set-iam-policy` | `URLS [URLS ...]` | POSITIONAL ARGUMENTS | URLs for buckets to apply the IAM policy to. |
| `gcloud storage buckets set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |
| `gcloud storage buckets set-iam-policy` | `--continue-on-error, -c` | FLAGS | If any operations are unsuccessful, the command will exit with a non-zero exit status after completing the remaining operations. |
| `gcloud storage buckets set-iam-policy` | `--etag=ETAG, -e ETAG` | FLAGS | Custom etag to set on IAM policy. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.
- Text taken verbatim (except the examples marked Adapted (see the Removed line above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Removed line above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/storage/buckets/set-iam-policy (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
