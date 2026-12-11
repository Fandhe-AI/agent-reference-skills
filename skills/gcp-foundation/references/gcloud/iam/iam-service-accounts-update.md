---
source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/service-accounts/update
---

# gcloud iam service-accounts update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud iam service-accounts update

Adapted (not in the official docs): in this help text, the `update` example adds `--project=PROJECT_ID`, the project that owns the account (Notes); the email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iam service-accounts update - update an IAM service account

SYNOPSIS
    gcloud iam service-accounts update SERVICE_ACCOUNT
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update an IAM service account.

    If the service account does not exist, this command returns a
    PERMISSION_DENIED error.

EXAMPLES
    To update the description and display name for a service account, run:

        $ gcloud iam service-accounts update \
            my-iam-account@my-project.iam.gserviceaccount.com \
            --description="Updated description." \
            --display-name="Updated Name" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     ServiceAccount resource - The service account to update. The account
     should be formatted either as a numeric service account ID or as an email,
     like this: 123456789876543212345 or my-iam-account@example.com. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument service_account on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SERVICE_ACCOUNT
          ID of the serviceAccount or fully qualified identifier for the
          serviceAccount.

          To set the service_account attribute:
          + provide the argument service_account on the command line.

FLAGS
     --description=DESCRIPTION
        The new textual description for the account.

     --display-name=DISPLAY_NAME
        The new textual name to display for the account.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the iam/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/iam/

NOTES
    These variants are also available:

        $ gcloud alpha iam service-accounts update

        $ gcloud beta iam service-accounts update
```

### gcloud beta iam service-accounts update

```text
NAME
    gcloud beta iam service-accounts update - update an IAM service account

SYNOPSIS
    gcloud beta iam service-accounts update SERVICE_ACCOUNT
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iam service-accounts update

```text
NAME
    gcloud alpha iam service-accounts update - update an IAM service account

SYNOPSIS
    gcloud alpha iam service-accounts update SERVICE_ACCOUNT
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud iam service-accounts update` | `SERVICE_ACCOUNT` | POSITIONAL ARGUMENTS | ID of the serviceAccount or fully qualified identifier for the serviceAccount. |
| `gcloud iam service-accounts update` | `--description=DESCRIPTION` | FLAGS | The new textual description for the account. |
| `gcloud iam service-accounts update` | `--display-name=DISPLAY_NAME` | FLAGS | The new textual name to display for the account. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property; the examples here use `--project=PROJECT_ID`. In the POSITIONAL ARGUMENTS above, the project attribute is set by `--project` (or the `core/project` property) when `SERVICE_ACCOUNT` is not a fully specified name, so `--project=PROJECT_ID` in the example must be the project that owns the account; use the account's full email or fully specified name. Replace the values in the example with your own, and check the account itself (for example with `describe`) before changing it.
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `my-iam-account@somedomain.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `my-iam-account@example.com` for `my-iam-account@somedomain.com`.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/service-accounts/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
