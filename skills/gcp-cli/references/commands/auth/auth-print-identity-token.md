---
source: https://docs.cloud.google.com/sdk/gcloud/reference/auth/print-identity-token
---

# gcloud auth print-identity-token

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud auth print-identity-token

```text
NAME
    gcloud auth print-identity-token - print an identity token for the
        specified account

SYNOPSIS
    gcloud auth print-identity-token [ACCOUNT_NAME] [--audiences=AUDIENCES]
        [--include-email]
        [--include-license --token-format=TOKEN_FORMAT; default="standard"]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Print an identity token for the specified account.

EXAMPLES
    To print identity tokens:

        $ gcloud auth print-identity-token

    To print identity token for account 'foo@example.com' whose audience is
    'https://service-hash-uc.a.run.app', run:

        $ gcloud auth print-identity-token foo@example.com \
            --audiences="https://service-hash-uc.a.run.app"

    To print identity token for an impersonated service account
    'my-account@example.iam.gserviceaccount.com' whose audience is
    'https://service-hash-uc.a.run.app', run:

        $ gcloud auth print-identity-token \
            --impersonate-service-account="my-account@example.iam.gserviceac\
        count.com" --audiences="https://service-hash-uc.a.run.app"

    To print identity token of a Compute Engine instance, which includes
    project and instance details as well as license codes for images associated
    with the instance, run:

        $ gcloud auth print-identity-token --token-format=full \
            --include-license

    To print identity token for an impersonated service account
    'my-account@example.iam.gserviceaccount.com', which includes the email
    address of the service account, run:

        $ gcloud auth print-identity-token \
            --impersonate-service-account="my-account@example.iam.gserviceac\
        count.com" --include-email

POSITIONAL ARGUMENTS
     [ACCOUNT_NAME]
        Account to print the identity token for. If not specified, the current
        active account will be used.

FLAGS
     --audiences=AUDIENCES
        Intended recipient of the token. Currently, only one audience can be
        specified.

     --include-email
        Specify whether or not service account email is included in the
        identity token. If specified, the token will contain 'email' and
        'email_verified' claims. This flag should only be used for impersonate
        service account.

     Parameters for Google Compute Engine instance identity tokens.

     --include-license
        Specify whether or not license codes for images associated with this
        instance are included in the identity token payload. Default is False.
        This flag does not have effect unless --token-format=full.

     --token-format=TOKEN_FORMAT; default="standard"
        Specify whether or not the project and instance details are included in
        the identity token payload. This flag only applies to Google Compute
        Engine instance identity tokens. See
        https://cloud.google.com/compute/docs/instances/verifying-instance-identity#token_format
        for more details on token format. TOKEN_FORMAT must be one of:
        standard, full.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha auth print-identity-token

        $ gcloud beta auth print-identity-token
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined.

```bash
gcloud auth print-identity-token \
    --impersonate-service-account="my-account@example.iam.gserviceaccount.com" \
    --audiences="https://service-hash-uc.a.run.app"

gcloud auth print-identity-token \
    --impersonate-service-account="my-account@example.iam.gserviceaccount.com" \
    --include-email
```

### gcloud beta auth print-identity-token

```text
NAME
    gcloud beta auth print-identity-token - print an identity token for the
        specified account

SYNOPSIS
    gcloud beta auth print-identity-token [ACCOUNT_NAME]
        [--audiences=AUDIENCES] [--include-email]
        [--include-license --token-format=TOKEN_FORMAT; default="standard"]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha auth print-identity-token

```text
NAME
    gcloud alpha auth print-identity-token - print an identity token for the
        specified account

SYNOPSIS
    gcloud alpha auth print-identity-token [ACCOUNT_NAME]
        [--audiences=AUDIENCES] [--include-email]
        [--include-license --token-format=TOKEN_FORMAT; default="standard"]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud auth print-identity-token` | `[ACCOUNT_NAME]` | POSITIONAL ARGUMENTS | Account to print the identity token for. (When it is omitted, the help says: "If not specified, the current active account will be used.") |
| `gcloud auth print-identity-token` | `--audiences=AUDIENCES` | FLAGS | Intended recipient of the token. |
| `gcloud auth print-identity-token` | `--include-email` | FLAGS | Specify whether or not service account email is included in the identity token. |
| `gcloud auth print-identity-token` | `--include-license` | FLAGS | Specify whether or not license codes for images associated with this instance are included in the identity token payload. |
| `gcloud auth print-identity-token` | `--token-format=TOKEN_FORMAT` | FLAGS | Specify whether or not the project and instance details are included in the identity token payload. Default: "standard". |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/auth/print-identity-token (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
