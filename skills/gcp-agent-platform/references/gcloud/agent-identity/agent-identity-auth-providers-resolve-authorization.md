---
source: https://docs.cloud.google.com/sdk/gcloud/reference/agent-identity/auth-providers/resolve-authorization
---

# gcloud agent-identity auth-providers resolve-authorization

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud agent-identity auth-providers resolve-authorization

Adapted (not in the official docs): in this help text, the `resolve-authorization` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`AUTH_PROVIDER_ID`, `CLIENT_USER_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud agent-identity auth-providers resolve-authorization - resolve
        authorization for a user on an auth provider

SYNOPSIS
    gcloud agent-identity auth-providers resolve-authorization
        (AUTH_PROVIDER : --location=LOCATION) --client-user-id=CLIENT_USER_ID
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Resolve an authorization for a user on an auth provider, creating one if it
    does not exist or returning an existing one.

EXAMPLES
    To resolve authorization for client user 'CLIENT_USER_ID' on auth provider
    'AUTH_PROVIDER_ID' in location 'us-central1' and project 'PROJECT_ID', run:

        $ gcloud agent-identity auth-providers resolve-authorization \
            AUTH_PROVIDER_ID --client-user-id=CLIENT_USER_ID \
            --location=us-central1 --project=PROJECT_ID

POSITIONAL ARGUMENTS
     AuthProvider resource - Name of the auth provider to resolve authorization
     for. Format:
     projects/{project}/locations/{location}/authProviders/{auth_provider} The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument auth_provider on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       AUTH_PROVIDER
          ID of the authProvider or fully qualified identifier for the
          authProvider.

          To set the auth_provider attribute:
          + provide the argument auth_provider on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the authProvider resource.

          To set the location attribute:
          + provide the argument auth_provider on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     --client-user-id=CLIENT_USER_ID
        User ID of the client for whom the authorization is resolved.

OPTIONAL FLAGS
     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the agentidentity/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/iam/docs/

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    These variants are also available:

        $ gcloud alpha agent-identity auth-providers resolve-authorization

        $ gcloud beta agent-identity auth-providers resolve-authorization
```

### gcloud beta agent-identity auth-providers resolve-authorization

```text
NAME
    gcloud beta agent-identity auth-providers resolve-authorization - resolve
        authorization for a user on an auth provider

SYNOPSIS
    gcloud beta agent-identity auth-providers resolve-authorization
        (AUTH_PROVIDER : --location=LOCATION) --client-user-id=CLIENT_USER_ID
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha agent-identity auth-providers resolve-authorization

```text
NAME
    gcloud alpha agent-identity auth-providers resolve-authorization - resolve
        authorization for a user on an auth provider

SYNOPSIS
    gcloud alpha agent-identity auth-providers resolve-authorization
        (AUTH_PROVIDER : --location=LOCATION) --client-user-id=CLIENT_USER_ID
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud agent-identity auth-providers resolve-authorization` | `AUTH_PROVIDER` | POSITIONAL ARGUMENTS | ID of the authProvider or fully qualified identifier for the authProvider. |
| `gcloud agent-identity auth-providers resolve-authorization` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the authProvider resource. |
| `gcloud agent-identity auth-providers resolve-authorization` | `--client-user-id=CLIENT_USER_ID` | REQUIRED FLAGS | User ID of the client for whom the authorization is resolved. |
| `gcloud agent-identity auth-providers resolve-authorization` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `resolve-authorization` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`AUTH_PROVIDER_ID`, `CLIENT_USER_ID`), also in their descriptions.
- Same as the DESCRIPTION in the help text above: the Agent Identity API Discovery document (`agentidentity` v1, https://agentidentity.googleapis.com/$discovery/rest?version=v1, retrieved 2026-11-14; also in the `rest/agentidentity` page of the gcp-foundation skill) describes `authProviders.resolveAuthorization` as "Resolves an authorization for a user on an auth provider, creating one if it does not exist or returning an existing one.", so this command can create an authorization record for the user; replace the project, auth provider and user ID in the example with your values before running it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/agent-identity/auth-providers/resolve-authorization (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
