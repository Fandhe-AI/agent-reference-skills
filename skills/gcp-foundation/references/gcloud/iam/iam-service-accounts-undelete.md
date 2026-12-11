---
source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/service-accounts/undelete
---

# gcloud iam service-accounts undelete

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud iam service-accounts undelete

Adapted (not in the official docs): in this help text, the `undelete` example adds the `--project=PROJECT_ID` placeholder, which does not select the target service account (Notes) and the existing resources with placeholders (`ACCOUNT_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iam service-accounts undelete - undelete a service account for a
        project

SYNOPSIS
    gcloud iam service-accounts undelete ACCOUNT_ID [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Undelete a service account for a project.

    If the service account does not exist, this command returns a
    PERMISSION_DENIED error.

EXAMPLES
    The following command undeletes a service account with unique id
    ACCOUNT_ID:

        $ gcloud iam service-accounts undelete ACCOUNT_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     ACCOUNT_ID
        The deleted service account's unique ID must be provided when using the
        undelete command. Unique IDs are a 21 digit number, such as
        103271949540120710052.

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

        $ gcloud alpha iam service-accounts undelete

        $ gcloud beta iam service-accounts undelete
```

### gcloud beta iam service-accounts undelete

```text
NAME
    gcloud beta iam service-accounts undelete - undelete a service account for
        a project

SYNOPSIS
    gcloud beta iam service-accounts undelete ACCOUNT_ID [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iam service-accounts undelete

```text
NAME
    gcloud alpha iam service-accounts undelete - undelete a service account for
        a project

SYNOPSIS
    gcloud alpha iam service-accounts undelete ACCOUNT_ID
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud iam service-accounts undelete` | `ACCOUNT_ID` | POSITIONAL ARGUMENTS | The deleted service account's unique ID must be provided when using the undelete command. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `undelete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property; the examples here use `--project=PROJECT_ID`. `--project` does not select the target service account in this command: the POSITIONAL ARGUMENTS above have no project attribute, so the account is determined by `SERVICE_ACCOUNT` (or `--iam-account` / `ACCOUNT_ID`, the email or numeric unique ID). Replace the values in the example with your own, and check the account itself (for example with `describe`) before changing it. Existing resources that the examples name with fixed numeric IDs (such as `123`) are written as placeholders (`ACCOUNT_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/service-accounts/undelete (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
