---
source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/service-accounts/disable
---

# gcloud iam service-accounts disable

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud iam service-accounts disable

Adapted (not in the official docs): in this help text, the `disable` example adds `--project=PROJECT_ID`, the project that owns the account (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iam service-accounts disable - disable an IAM service account

SYNOPSIS
    gcloud iam service-accounts disable SERVICE_ACCOUNT [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Disable an IAM service account. After the service account is disabled,
    credential generation and API requests using this service account will
    fail. Using gcloud iam service-accounts enable to re-enable it.

    If the service account does not exist, this command returns a
    PERMISSION_DENIED error.

EXAMPLES
    To disable a service account from your project, run:

        $ gcloud iam service-accounts disable \
            my-iam-account@my-project.iam.gserviceaccount.com \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     ServiceAccount resource - The IAM service account to disable. This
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

        $ gcloud alpha iam service-accounts disable

        $ gcloud beta iam service-accounts disable
```

### gcloud beta iam service-accounts disable

```text
NAME
    gcloud beta iam service-accounts disable - disable an IAM service account

SYNOPSIS
    gcloud beta iam service-accounts disable SERVICE_ACCOUNT
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iam service-accounts disable

```text
NAME
    gcloud alpha iam service-accounts disable - disable an IAM service account

SYNOPSIS
    gcloud alpha iam service-accounts disable SERVICE_ACCOUNT
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud iam service-accounts disable` | `SERVICE_ACCOUNT` | POSITIONAL ARGUMENTS | ID of the serviceAccount or fully qualified identifier for the serviceAccount. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `disable` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property; the examples here use `--project=PROJECT_ID`. In the POSITIONAL ARGUMENTS above, the project attribute is set by `--project` (or the `core/project` property) when `SERVICE_ACCOUNT` is not a fully specified name, so `--project=PROJECT_ID` in the example must be the project that owns the account; use the account's full email or fully specified name. Replace the values in the example with your own, and check the account itself (for example with `describe`) before changing it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/service-accounts/disable (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
