---
source: https://docs.cloud.google.com/sdk/gcloud/reference/auth/revoke
---

# gcloud auth revoke

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud auth revoke

```text
NAME
    gcloud auth revoke - revoke access credentials for an account

SYNOPSIS
    gcloud auth revoke [ACCOUNTS ...] [--all] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Revokes credentials for the specified user accounts, service accounts or
    external accounts (workload identity pools).

    When given a user account, this command revokes the user account token on
    the server. If the revocation is successful, or if the token has already
    been revoked, this command removes the credential from the local machine.

    When given a service account, this command does not revoke the service
    account token on the server because service account tokens are not
    revocable. Instead, it will print a warning and remove the credential from
    the local machine. When used with a service account, this command has only
    a local effect and the key associated with the service account is not
    deleted. This can be done by executing gcloud iam service-accounts keys
    delete after revoke.

    When given an external account (workload identity pool), whether
    impersonated or not, the command does not revoke the corresponding token on
    the server because these tokens are not revocable. The underlying external
    credentials (OIDC, AWS, etc.) used to generate these access tokens have to
    be revoked too, but gcloud has no control over that. Instead, it will print
    a warning and remove the credential from the local machine.

    If no account is specified, this command revokes credentials for the
    currently active account, effectively logging out of that account. If --all
    is given, the behaviors described above apply individually to each account
    in the list.

    You can revoke credentials when you want to prevent gcloud and other Google
    Cloud CLI tools from using the specified account. You do not need to revoke
    credentials to switch between accounts.

POSITIONAL ARGUMENTS
     [ACCOUNTS ...]
        Accounts whose credentials are to be revoked.

FLAGS
     --all
        Revoke credentials for all accounts.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha auth revoke

        $ gcloud beta auth revoke
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud auth revoke \
    --project=PROJECT_ID
```

### gcloud beta auth revoke

```text
NAME
    gcloud beta auth revoke - revoke access credentials for an account

SYNOPSIS
    gcloud beta auth revoke [ACCOUNTS ...] [--all] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha auth revoke

```text
NAME
    gcloud alpha auth revoke - revoke access credentials for an account

SYNOPSIS
    gcloud alpha auth revoke [ACCOUNTS ...] [--all] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud auth revoke` | `[ACCOUNTS ...]` | POSITIONAL ARGUMENTS | Accounts whose credentials are to be revoked. |
| `gcloud auth revoke` | `--all` | FLAGS | Revoke credentials for all accounts. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud auth revoke` has no EXAMPLES in any release track on this page; this page adds a minimal example after its help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out. Before running `gcloud auth revoke`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/auth/revoke (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
