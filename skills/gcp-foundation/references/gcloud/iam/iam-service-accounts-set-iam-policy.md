---
source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/service-accounts/set-iam-policy
---

# gcloud iam service-accounts set-iam-policy

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud iam service-accounts set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iam service-accounts set-iam-policy - set IAM policy for a service
        account

SYNOPSIS
    gcloud iam service-accounts set-iam-policy SERVICE_ACCOUNT POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command replaces the existing IAM policy for a service account, given
    an IAM_ACCOUNT and a file encoded in JSON or YAML that contains the IAM
    policy. If the given policy file specifies an "etag" value, then the
    replacement will succeed only if the policy already in place matches that
    etag. (An etag obtained via $ gcloud iam service-accounts get-iam-policy
    will prevent the replacement if the policy for the service account has been
    subsequently updated.) A policy file that does not contain an etag value
    will replace any existing policy for the service account.

    If the service account does not exist, this command returns a
    PERMISSION_DENIED error.

    When managing IAM roles, you can treat a service account either as a
    resource or as an identity. This command is to set the iam policy of a
    service account resource. There are other gcloud commands to manage IAM
    policies for other types of resources. For example, to manage IAM policies
    on a project, use the $ gcloud projects commands.

EXAMPLES
    See https://cloud.google.com/iam/docs/managing-policies for details of the
    policy file format and contents.

POSITIONAL ARGUMENTS
     SERVICE_ACCOUNT
        The service account whose policy to set. The account should be
        formatted either as a numeric service account ID or as an email, like
        this: 123456789876543212345 or my-iam-account@example.com.

     POLICY_FILE
        Path to a local JSON or YAML formatted file containing a valid policy.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha iam service-accounts set-iam-policy

        $ gcloud beta iam service-accounts set-iam-policy
```

Adapted (not in the official docs): read-only example in place of the removed `set-iam-policy` example; it shows the current IAM policy of the same resource and changes nothing (see Notes).

```bash
gcloud iam service-accounts get-iam-policy my-iam-account@my-project.iam.gserviceaccount.com \
    --project=PROJECT_ID
```

### gcloud beta iam service-accounts set-iam-policy

```text
NAME
    gcloud beta iam service-accounts set-iam-policy - set IAM policy for a
        service account

SYNOPSIS
    gcloud beta iam service-accounts set-iam-policy SERVICE_ACCOUNT POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iam service-accounts set-iam-policy

```text
NAME
    gcloud alpha iam service-accounts set-iam-policy - set IAM policy for a
        service account

SYNOPSIS
    gcloud alpha iam service-accounts set-iam-policy SERVICE_ACCOUNT
        POLICY_FILE [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud iam service-accounts set-iam-policy` | `SERVICE_ACCOUNT` | POSITIONAL ARGUMENTS | The service account whose policy to set. |
| `gcloud iam service-accounts set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `my-iam-account@somedomain.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `my-iam-account@example.com` for `my-iam-account@somedomain.com`.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/service-accounts/set-iam-policy (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
