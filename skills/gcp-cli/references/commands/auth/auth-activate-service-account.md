---
source: https://docs.cloud.google.com/sdk/gcloud/reference/auth/activate-service-account
---

# gcloud auth activate-service-account

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud auth activate-service-account

Adapted (not in the official docs): in this help text, the email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud auth activate-service-account - authorize access to Google Cloud
        with a service account

SYNOPSIS
    gcloud auth activate-service-account [ACCOUNT] --key-file=KEY_FILE
        [--password-file=PASSWORD_FILE | --prompt-for-password]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    To allow gcloud (and other tools in Google Cloud CLI) to use service
    account credentials to make requests, use this command to import these
    credentials from a file that contains a private authorization key, and
    activate them for use in gcloud. gcloud auth activate-service-account
    serves the same function as gcloud auth login but uses a service account
    rather than Google user credentials.

    For more information on authorization and credential types, see:
    https://cloud.google.com/sdk/docs/authorizing.

    Key File

    To obtain the key file for this command, use either the Google Cloud
    Console (https://console.cloud.google.com) or gcloud iam service-accounts
    keys create. The key file can be .json (preferred) or .p12 (legacy) format.
    In the case of legacy .p12 files, a separate password might be required and
    is displayed in the Console when you create the key.

    Credentials

    Credentials will also be activated (similar to running gcloud config set
    account [ACCOUNT_NAME]).

    If a project is specified using the --project flag, the project is set in
    active configuration, which is the same as running gcloud config set
    project [PROJECT_NAME]. Any previously active credentials, will be retained
    (though no longer default) and can be displayed by running gcloud auth
    list.

    If you want to delete previous credentials, see gcloud auth revoke.

    Note: Service accounts use client quotas for tracking usage.

EXAMPLES
    To authorize gcloud to access Google Cloud using an existing service
    account while also specifying a project, run:

        $ gcloud auth activate-service-account SERVICE_ACCOUNT@example.com \
        --key-file=/path/key.json --project=PROJECT_ID

POSITIONAL ARGUMENTS
     [ACCOUNT]
        E-mail address of the service account.

REQUIRED FLAGS
     --key-file=KEY_FILE
        Path to the private key file.

OPTIONAL FLAGS
     At most one of these can be specified:

       --password-file=PASSWORD_FILE
          Path to a file containing the password for the service account
          private key (only for a .p12 file).

       --prompt-for-password
          Prompt for the password for the service account private key (only for
          a .p12 file).

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha auth activate-service-account

        $ gcloud beta auth activate-service-account
```

### gcloud beta auth activate-service-account

```text
NAME
    gcloud beta auth activate-service-account - authorize access to Google
        Cloud with a service account

SYNOPSIS
    gcloud beta auth activate-service-account [ACCOUNT] --key-file=KEY_FILE
        [--password-file=PASSWORD_FILE | --prompt-for-password]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha auth activate-service-account

```text
NAME
    gcloud alpha auth activate-service-account - authorize access to Google
        Cloud with a service account

SYNOPSIS
    gcloud alpha auth activate-service-account [ACCOUNT] --key-file=KEY_FILE
        [--password-file=PASSWORD_FILE | --prompt-for-password]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud auth activate-service-account` | `[ACCOUNT]` | POSITIONAL ARGUMENTS | E-mail address of the service account. |
| `gcloud auth activate-service-account` | `--key-file=KEY_FILE` | REQUIRED FLAGS | Path to the private key file. |
| `gcloud auth activate-service-account` | `--password-file=PASSWORD_FILE` | OPTIONAL FLAGS | Path to a file containing the password for the service account private key (only for a .p12 file). |
| `gcloud auth activate-service-account` | `--prompt-for-password` | OPTIONAL FLAGS | Prompt for the password for the service account private key (only for a .p12 file). |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `SERVICE_ACCOUNT@DOMAIN.COM` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `SERVICE_ACCOUNT@example.com` for `SERVICE_ACCOUNT@DOMAIN.COM`.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/auth/activate-service-account (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
