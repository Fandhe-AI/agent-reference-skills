---
source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/service-accounts/describe
---

# gcloud iam service-accounts describe

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud iam service-accounts describe

Adapted (not in the official docs): in this help text, the `describe` example adds the `--project=PROJECT_ID` placeholder, which does not select the target service account (Notes), for checking a resource before a change (give it the same account as the change; Notes); the email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iam service-accounts describe - show metadata for a service account
        from a project

SYNOPSIS
    gcloud iam service-accounts describe SERVICE_ACCOUNT [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command shows metadata for a service account.

    This call can fail for the following reasons:
      o The specified service account does not exist. In this case, you
        receive a PERMISSION_DENIED error.
      o The active user does not have permission to access the given service
        account.

EXAMPLES
    To print metadata for a service account from your project, run:

        $ gcloud iam service-accounts describe \
            my-iam-account@my-project.iam.gserviceaccount.com \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     SERVICE_ACCOUNT
        The service account to describe. The account should be formatted either
        as a numeric service account ID or as an email, like this:
        123456789876543212345 or my-iam-account@example.com.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha iam service-accounts describe

        $ gcloud beta iam service-accounts describe
```

### gcloud beta iam service-accounts describe

```text
NAME
    gcloud beta iam service-accounts describe - show metadata for a service
        account from a project

SYNOPSIS
    gcloud beta iam service-accounts describe SERVICE_ACCOUNT
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iam service-accounts describe

```text
NAME
    gcloud alpha iam service-accounts describe - show metadata for a service
        account from a project

SYNOPSIS
    gcloud alpha iam service-accounts describe SERVICE_ACCOUNT
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud iam service-accounts describe` | `SERVICE_ACCOUNT` | POSITIONAL ARGUMENTS | The service account to describe. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `my-iam-account@somedomain.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `my-iam-account@example.com` for `my-iam-account@somedomain.com`.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same account as the change (`--project` does not select the target service account: the POSITIONAL ARGUMENTS above have no project attribute, so the account is determined by `SERVICE_ACCOUNT`). Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/service-accounts/describe (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
