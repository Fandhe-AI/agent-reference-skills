---
source: https://docs.cloud.google.com/sdk/gcloud/reference/container/binauthz/policy/set-iam-policy
---

# gcloud container binauthz policy set-iam-policy

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud container binauthz policy set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container binauthz policy set-iam-policy - set the IAM policy for a
        Binary Authorization policy

SYNOPSIS
    gcloud container binauthz policy set-iam-policy POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    See https://cloud.google.com/iam/docs/managing-policies for details of the
    policy file format and contents.

POSITIONAL ARGUMENTS
     POLICY_FILE
        The JSON or YAML file containing the IAM policy.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container binauthz policy set-iam-policy

        $ gcloud beta container binauthz policy set-iam-policy
```

### gcloud beta container binauthz policy set-iam-policy

```text
NAME
    gcloud beta container binauthz policy set-iam-policy - set the IAM policy
        for a Binary Authorization policy

SYNOPSIS
    gcloud beta container binauthz policy set-iam-policy POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container binauthz policy set-iam-policy

```text
NAME
    gcloud alpha container binauthz policy set-iam-policy - set the IAM policy
        for a Binary Authorization policy

SYNOPSIS
    gcloud alpha container binauthz policy set-iam-policy POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]
```

## Notes

- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To see the current policy, use the `get-iam-policy` command of the same group where it exists. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`.
- Text taken verbatim (except the examples marked Adapted (see the Removed line above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Removed line above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/container/binauthz/policy/set-iam-policy (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
