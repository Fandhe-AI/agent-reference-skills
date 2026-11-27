---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/agent-identity/auth-providers/resolve-authorization
---

# gcloud agent-identity auth-providers resolve-authorization

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta agent-identity auth-providers resolve-authorization

Adapted (not in the official docs): in this help text, the `resolve-authorization` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`AUTH_PROVIDER_ID`, `CLIENT_USER_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta agent-identity auth-providers resolve-authorization - resolve
        authorization for a user on an auth provider

SYNOPSIS
    gcloud beta agent-identity auth-providers resolve-authorization
        (AUTH_PROVIDER : --location=LOCATION) --client-user-id=CLIENT_USER_ID
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To resolve authorization for client user 'CLIENT_USER_ID' on auth provider
    'my-auth-provider' in location 'us-central1' and project 'PROJECT_ID', run:

        $ gcloud beta agent-identity auth-providers resolve-authorization \
            AUTH_PROVIDER_ID --client-user-id=CLIENT_USER_ID \
            --location=us-central1 --project=PROJECT_ID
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

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta agent-identity auth-providers resolve-authorization` | `AUTH_PROVIDER` | POSITIONAL ARGUMENTS | ID of the authProvider or fully qualified identifier for the authProvider. |
| `gcloud beta agent-identity auth-providers resolve-authorization` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the authProvider resource. |
| `gcloud beta agent-identity auth-providers resolve-authorization` | `--client-user-id=CLIENT_USER_ID` | REQUIRED FLAGS | The user ID of the client for whom the authorization is resolved. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-26) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `resolve-authorization` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`AUTH_PROVIDER_ID`, `CLIENT_USER_ID`), also in their descriptions.
- Not in the help text: the Agent Identity API Discovery document (`agentidentity` v1, https://agentidentity.googleapis.com/$discovery/rest?version=v1, retrieved 2026-11-14; also in the `rest/agentidentity` page of the gcp-foundation skill) describes `authProviders.resolveAuthorization` as "Resolves an authorization for a user on an auth provider, creating one if it does not exist or returning an existing one.", so this command can create an authorization record for the user; replace the project, auth provider and user ID in the example with your values before running it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-11-26), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/agent-identity/auth-providers/resolve-authorization (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
