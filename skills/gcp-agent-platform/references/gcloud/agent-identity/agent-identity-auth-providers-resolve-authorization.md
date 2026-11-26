---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/agent-identity/auth-providers/resolve-authorization
---

# gcloud agent-identity auth-providers resolve-authorization

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta agent-identity auth-providers resolve-authorization

```text
NAME
    gcloud beta agent-identity auth-providers resolve-authorization - resolve
        authorization for a user on an auth provider

SYNOPSIS
    gcloud beta agent-identity auth-providers resolve-authorization
        (AUTH_PROVIDER : --location=LOCATION) --client-user-id=CLIENT_USER_ID
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To resolve authorization for client user 'my-user' on auth provider
    'my-auth-provider' in location 'us-central1' and project 'my-project', run:

        $ gcloud beta agent-identity auth-providers resolve-authorization \
            my-auth-provider --client-user-id=my-user \
            --location=us-central1 --project=my-project
```

### gcloud alpha agent-identity auth-providers resolve-authorization

```text
NAME
    gcloud alpha agent-identity auth-providers resolve-authorization - resolve
        authorization for a user on an auth provider

SYNOPSIS
    gcloud alpha agent-identity auth-providers resolve-authorization
        (AUTH_PROVIDER : --location=LOCATION) --client-user-id=CLIENT_USER_ID
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Group | Description |
| --- | --- | --- | --- | --- |
| `gcloud beta agent-identity auth-providers resolve-authorization` | `AUTH_PROVIDER` | POSITIONAL ARGUMENTS | This must be specified. | ID of the authProvider or fully qualified identifier for the authProvider. |
| `gcloud beta agent-identity auth-providers resolve-authorization` | `--location=LOCATION` | POSITIONAL ARGUMENTS | This must be specified. | The location id of the authProvider resource. |
| `gcloud beta agent-identity auth-providers resolve-authorization` | `--client-user-id=CLIENT_USER_ID` | REQUIRED FLAGS | — | The user ID of the client for whom the authorization is resolved. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-26) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description, verbatim. Group lists, from the outermost, the conditions that the help gives for the groups an argument is nested in (for example "This must be specified. / At most one of these can be specified:") and the first sentence of the help line that introduces its sub-group (for example "Configuration for 3-legged OAuth (3LO) authentication."): a condition such as "At most one of these" applies to the sub-groups listed under it, and the flags of one sub-group are used together; a flag in REQUIRED FLAGS is required only as those conditions say; sub-groups and the conditions inside each description (such as "must be specified if any of the other arguments in this group are specified") are in the help text. Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-11-26).
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/agent-identity/auth-providers/resolve-authorization (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
