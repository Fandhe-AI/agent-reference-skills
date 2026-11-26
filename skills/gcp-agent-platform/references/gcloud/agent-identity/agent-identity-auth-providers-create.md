---
source: https://docs.cloud.google.com/sdk/gcloud/reference/agent-identity/auth-providers/create
---

# gcloud agent-identity auth-providers create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud agent-identity auth-providers create

Adapted (not in the official docs): in this help text, the example reads the API key from a flags file (`--flags-file=api-key-flags.yaml`) instead of the command line; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud agent-identity auth-providers create - create an auth provider

SYNOPSIS
    gcloud agent-identity auth-providers create AUTH_PROVIDER
        (--api-key=API_KEY
          | [--connector-reference-auth-provider=CONNECTOR_REFERENCE_AUTH_PROVIDER : --connector-reference-auth-provider-authorization-details=CONNECTOR_REFERENCE_AUTH_PROVIDER_AUTHORIZATION_DETAILS] | --three-legged-oauth-authorization-url=THREE_LEGGED_OAUTH_AUTHORIZATION_URL --three-legged-oauth-client-id=THREE_LEGGED_OAUTH_CLIENT_ID --three-legged-oauth-client-secret=THREE_LEGGED_OAUTH_CLIENT_SECRET --three-legged-oauth-default-continue-uri=THREE_LEGGED_OAUTH_DEFAULT_CONTINUE_URI --three-legged-oauth-enable-pkce --three-legged-oauth-token-url=THREE_LEGGED_OAUTH_TOKEN_URL | --two-legged-oauth-client-id=TWO_LEGGED_OAUTH_CLIENT_ID --two-legged-oauth-client-secret=TWO_LEGGED_OAUTH_CLIENT_SECRET --two-legged-oauth-token-url=TWO_LEGGED_OAUTH_TOKEN_URL | --xaa-auth-provider-additional-parameters=[XAA_AUTH_PROVIDER_ADDITIONAL_PARAMETERS,
          ...]
          --xaa-auth-provider-client-assertion-jwt-id=XAA_AUTH_PROVIDER_CLIENT_ASSERTION_JWT_ID | --xaa-auth-provider-client-secret=XAA_AUTH_PROVIDER_CLIENT_SECRET --xaa-auth-provider-client-secret-id=XAA_AUTH_PROVIDER_CLIENT_SECRET_ID [--xaa-auth-provider-custom-issuer-token-url=XAA_AUTH_PROVIDER_CUSTOM_ISSUER_TOKEN_URL : --xaa-auth-provider-custom-issuer=XAA_AUTH_PROVIDER_CUSTOM_ISSUER] --xaa-auth-provider-id-token-input-jag=XAA_AUTH_PROVIDER_ID_TOKEN_INPUT_JAG --xaa-auth-provider-id-token-input-jag-additional-claims=XAA_AUTH_PROVIDER_ID_TOKEN_INPUT_JAG_ADDITIONAL_CLAIMS)
        [--allowed-scopes=[ALLOWED_SCOPES,...]]
        [--blocked-scopes=[BLOCKED_SCOPES,...]] [--description=DESCRIPTION]
        [--labels=[LABELS,...]] [--location=LOCATION] [--request-id=REQUEST_ID]
        [--workload-ids=[WORKLOAD_IDS,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new auth provider in a given project and location.

EXAMPLES
    To create an API key auth provider 'my-auth-provider' in location
    'us-central1' and project 'my-project', run:

        $ gcloud agent-identity auth-providers create my-auth-provider \
            --location=us-central1 --project=my-project --flags-file=api-key-flags.yaml

POSITIONAL ARGUMENTS
     AuthProvider resource - Identifier. The full resource name of the auth
     provider. Format:
     projects/{project}/locations/{location}/authProviders/{auth_provider} This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument auth_provider on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument auth_provider on the command line with a fully
        specified name;
      * provide the argument --location on the command line.

     This must be specified.

       AUTH_PROVIDER
          ID of the authProvider or fully qualified identifier for the
          authProvider.

          To set the auth_provider attribute:
          + provide the argument auth_provider on the command line.

REQUIRED FLAGS
     Required. Parameters specific to the auth provider type.

     This must be specified.

       Arguments for the type.

       At most one of these can be specified:

         Configuration for API key authentication.

         --api-key=API_KEY
            The API key for this auth provider.

         Configuration parameters for the Connector Reference auth provider.

         --connector-reference-auth-provider=CONNECTOR_REFERENCE_AUTH_PROVIDER
            The name of the referenced connector.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --connector-reference-auth-provider-authorization-details=CONNECTOR_REFERENCE_AUTH_PROVIDER_AUTHORIZATION_DETAILS
            Rich Authorization Requests (RFC 9396) detailing targeted OAuth
            resources/scopes, formatted as a JSON array of JSON objects.

         Configuration for 3-legged OAuth (3LO) authentication.

         --three-legged-oauth-authorization-url=THREE_LEGGED_OAUTH_AUTHORIZATION_URL
            The authorization endpoint to send users to for consenting to
            delegate to the agent. For example,
            "https://auth.atlassian.com/authorize".

         --three-legged-oauth-client-id=THREE_LEGGED_OAUTH_CLIENT_ID
            The client ID of the OAuth client.

         --three-legged-oauth-client-secret=THREE_LEGGED_OAUTH_CLIENT_SECRET
            The client secret of the OAuth client.

         --three-legged-oauth-default-continue-uri=THREE_LEGGED_OAUTH_DEFAULT_CONTINUE_URI
            The default continue URI for the 3LO flow, used when no continue
            URI is provided in the RetrieveCredentials request.

         --three-legged-oauth-enable-pkce
            Enables Proof Key for Code Exchange (PKCE) for the OAuth flow to
            prevent authorization code interception attacks.

         --three-legged-oauth-token-url=THREE_LEGGED_OAUTH_TOKEN_URL
            The token endpoint for requesting tokens on behalf of an end user.
            For example, "https://auth.atlassian.com/oauth/token".

         Configuration for 2-legged OAuth (2LO) authentication.

         --two-legged-oauth-client-id=TWO_LEGGED_OAUTH_CLIENT_ID
            The client ID of the OAuth client.

         --two-legged-oauth-client-secret=TWO_LEGGED_OAUTH_CLIENT_SECRET
            The client secret of the OAuth client.

         --two-legged-oauth-token-url=TWO_LEGGED_OAUTH_TOKEN_URL
            The token endpoint of the OAuth client.

         Configuration parameters for the Cross-App Access auth provider.

         --xaa-auth-provider-additional-parameters=[XAA_AUTH_PROVIDER_ADDITIONAL_PARAMETERS,...]
            Additional parameters to be passed to the token endpoint.

             KEY
                Sets KEY value.

             VALUE
                Sets VALUE value.

            Shorthand Example:

                --xaa-auth-provider-additional-parameters=string=string

            JSON Example:

                --xaa-auth-provider-additional-parameters='{"string": "string"}'

            File Example:

                --xaa-auth-provider-additional-parameters=path_to_file.(yaml|json)

         Arguments for the client authentication.

         At most one of these can be specified:

           Configuration for client ID and client assertion JWT authentication.

           --xaa-auth-provider-client-assertion-jwt-id=XAA_AUTH_PROVIDER_CLIENT_ASSERTION_JWT_ID
              The client identifier.

           Configuration for client ID and client secret authentication.

           --xaa-auth-provider-client-secret=XAA_AUTH_PROVIDER_CLIENT_SECRET
              The client secret.

              This flag argument must be specified if any of the other
              arguments in this group are specified.

           --xaa-auth-provider-client-secret-id=XAA_AUTH_PROVIDER_CLIENT_SECRET_ID
              The client identifier.

              This flag argument must be specified if any of the other
              arguments in this group are specified.

         Arguments for the issuer type.

         At most one of these can be specified:

           Configuration for a custom or third-party authorization server
           issuer.

           --xaa-auth-provider-custom-issuer-token-url=XAA_AUTH_PROVIDER_CUSTOM_ISSUER_TOKEN_URL
              The token endpoint of the target OAuth authorization server to
              retrieve resource tokens.

              This flag argument must be specified if any of the other
              arguments in this group are specified.

           --xaa-auth-provider-custom-issuer=XAA_AUTH_PROVIDER_CUSTOM_ISSUER
              The issuer identifier of the target Authorization Server.

         Arguments for the identity source.

         At most one of these can be specified:

           Defines how to process an input ID token to obtain an ID-JAG.

           Arguments for the id jag source.

           At most one of these can be specified:

             AuthProvider resource - The resource name of the ID-JAG auth
             provider. Format:
             "projects/{project}/locations/{location}/authProviders/{auth_provider}"
             This represents a Cloud resource. (NOTE) Some attributes are not
             given arguments in this group but can be set in other ways.

             To set the project attribute:
              * provide the argument --xaa-auth-provider-id-token-input-jag
                on the command line with a fully specified name;
              * provide the argument --project on the command line;
              * set the property core/project.

             To set the location attribute:
              * provide the argument --xaa-auth-provider-id-token-input-jag
                on the command line with a fully specified name;
              * provide the argument --location on the command line.

             --xaa-auth-provider-id-token-input-jag=XAA_AUTH_PROVIDER_ID_TOKEN_INPUT_JAG
                ID of the authProvider or fully qualified identifier for the
                authProvider.

                To set the auth-provider attribute:
                * provide the argument --xaa-auth-provider-id-token-input-jag
                  on the command line.

           --xaa-auth-provider-id-token-input-jag-additional-claims=XAA_AUTH_PROVIDER_ID_TOKEN_INPUT_JAG_ADDITIONAL_CLAIMS
              Optional additional claims to include when fetching an ID-JAG.

OPTIONAL FLAGS
     --allowed-scopes=[ALLOWED_SCOPES,...]
        List of scopes that are allowed to be requested for this auth provider.
        If this list is non-empty, only scopes within this list may be
        requested. If this list is empty, all scopes may be requested. Scopes
        appearing in blocked_scopes are disallowed even if they appear in
        allowed_scopes. The number of allowed scopes is limited to 200.

     --blocked-scopes=[BLOCKED_SCOPES,...]
        List of scopes that are blocked from being requested for this auth
        provider. If a scope appears in this list, it will not be requested,
        even if it also appears in allowed_scopes. blocked_scopes takes
        precedence over allowed_scopes. The number of blocked scopes is limited
        to 200.

     --description=DESCRIPTION
        Description of the resource. Must be less than 256 characters.

     --labels=[LABELS,...]
        Labels as key-value pairs.

         KEY
            Keys must start with a lowercase character and contain only hyphens
            (-), underscores (_), lowercase characters, and numbers.

         VALUE
            Values must contain only hyphens (-), underscores (_), lowercase
            characters, and numbers.

        Shorthand Example:

            --labels=string=string

        JSON Example:

            --labels='{"string": "string"}'

        File Example:

            --labels=path_to_file.(yaml|json)

     --location=LOCATION
        For resources [auth_provider, xaa-auth-provider-id-token-input-jag],
        provides fallback value for resource location attribute. When the
        resource's full URI path is not provided, location will fallback to
        this flag value.

     --request-id=REQUEST_ID
        An optional request ID to identify requests. Specify a unique request
        ID so that if you must retry your request, the server will know to
        ignore the request if it has already been completed. The server will
        guarantee that for at least 60 minutes since the first request.

        For example, consider a situation where you make an initial request and
        the request times out. If you make the request again with the same
        request ID, the server can check if original operation with the same
        request ID was received, and if so, will ignore the second request.
        This prevents clients from accidentally creating duplicate commitments.

        The request ID must be a valid UUID with the exception that zero UUID
        is not supported (00000000-0000-0000-0000-000000000000).

     --workload-ids=[WORKLOAD_IDS,...]
        Identifiers for the agents that will use this auth provider, starting
        with principal://. For example:
        principal://agents.global.org-${ORG_ID}.system.id.goog/resources/aiplatform/projects/{PROJECT_ID}/locations/{LOCATIONS}/reasoningEngines/{ID}

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the agentidentity/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/iam/docs/

NOTES
    These variants are also available:

        $ gcloud alpha agent-identity auth-providers create

        $ gcloud beta agent-identity auth-providers create
```

### gcloud beta agent-identity auth-providers create

```text
NAME
    gcloud beta agent-identity auth-providers create - create an auth provider

SYNOPSIS
    gcloud beta agent-identity auth-providers create AUTH_PROVIDER
        (--api-key=API_KEY
          | [--connector-reference-auth-provider=CONNECTOR_REFERENCE_AUTH_PROVIDER : --connector-reference-auth-provider-authorization-details=CONNECTOR_REFERENCE_AUTH_PROVIDER_AUTHORIZATION_DETAILS] | --three-legged-oauth-authorization-url=THREE_LEGGED_OAUTH_AUTHORIZATION_URL --three-legged-oauth-client-id=THREE_LEGGED_OAUTH_CLIENT_ID --three-legged-oauth-client-secret=THREE_LEGGED_OAUTH_CLIENT_SECRET --three-legged-oauth-default-continue-uri=THREE_LEGGED_OAUTH_DEFAULT_CONTINUE_URI --three-legged-oauth-enable-pkce --three-legged-oauth-token-url=THREE_LEGGED_OAUTH_TOKEN_URL | --two-legged-oauth-client-id=TWO_LEGGED_OAUTH_CLIENT_ID --two-legged-oauth-client-secret=TWO_LEGGED_OAUTH_CLIENT_SECRET --two-legged-oauth-token-url=TWO_LEGGED_OAUTH_TOKEN_URL | --xaa-auth-provider-additional-parameters=[XAA_AUTH_PROVIDER_ADDITIONAL_PARAMETERS,
          ...]
          --xaa-auth-provider-client-assertion-jwt-id=XAA_AUTH_PROVIDER_CLIENT_ASSERTION_JWT_ID | --xaa-auth-provider-client-secret=XAA_AUTH_PROVIDER_CLIENT_SECRET --xaa-auth-provider-client-secret-id=XAA_AUTH_PROVIDER_CLIENT_SECRET_ID [--xaa-auth-provider-custom-issuer-token-url=XAA_AUTH_PROVIDER_CUSTOM_ISSUER_TOKEN_URL : --xaa-auth-provider-custom-issuer=XAA_AUTH_PROVIDER_CUSTOM_ISSUER] --xaa-auth-provider-id-token-input-jag=XAA_AUTH_PROVIDER_ID_TOKEN_INPUT_JAG --xaa-auth-provider-id-token-input-jag-additional-claims=XAA_AUTH_PROVIDER_ID_TOKEN_INPUT_JAG_ADDITIONAL_CLAIMS)
        [--allowed-scopes=[ALLOWED_SCOPES,...]]
        [--blocked-scopes=[BLOCKED_SCOPES,...]] [--description=DESCRIPTION]
        [--labels=[LABELS,...]] [--location=LOCATION] [--request-id=REQUEST_ID]
        [--workload-ids=[WORKLOAD_IDS,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha agent-identity auth-providers create

```text
NAME
    gcloud alpha agent-identity auth-providers create - create an auth provider

SYNOPSIS
    gcloud alpha agent-identity auth-providers create AUTH_PROVIDER
        (--api-key=API_KEY
          | [--connector-reference-auth-provider=CONNECTOR_REFERENCE_AUTH_PROVIDER : --connector-reference-auth-provider-authorization-details=CONNECTOR_REFERENCE_AUTH_PROVIDER_AUTHORIZATION_DETAILS] | --three-legged-oauth-authorization-url=THREE_LEGGED_OAUTH_AUTHORIZATION_URL --three-legged-oauth-client-id=THREE_LEGGED_OAUTH_CLIENT_ID --three-legged-oauth-client-secret=THREE_LEGGED_OAUTH_CLIENT_SECRET --three-legged-oauth-default-continue-uri=THREE_LEGGED_OAUTH_DEFAULT_CONTINUE_URI --three-legged-oauth-enable-pkce --three-legged-oauth-token-url=THREE_LEGGED_OAUTH_TOKEN_URL | --two-legged-oauth-client-id=TWO_LEGGED_OAUTH_CLIENT_ID --two-legged-oauth-client-secret=TWO_LEGGED_OAUTH_CLIENT_SECRET --two-legged-oauth-token-url=TWO_LEGGED_OAUTH_TOKEN_URL | --xaa-auth-provider-additional-parameters=[XAA_AUTH_PROVIDER_ADDITIONAL_PARAMETERS,
          ...]
          --xaa-auth-provider-client-assertion-jwt-id=XAA_AUTH_PROVIDER_CLIENT_ASSERTION_JWT_ID | --xaa-auth-provider-client-secret=XAA_AUTH_PROVIDER_CLIENT_SECRET --xaa-auth-provider-client-secret-id=XAA_AUTH_PROVIDER_CLIENT_SECRET_ID [--xaa-auth-provider-custom-issuer-token-url=XAA_AUTH_PROVIDER_CUSTOM_ISSUER_TOKEN_URL : --xaa-auth-provider-custom-issuer=XAA_AUTH_PROVIDER_CUSTOM_ISSUER] --xaa-auth-provider-id-token-input-jag=XAA_AUTH_PROVIDER_ID_TOKEN_INPUT_JAG --xaa-auth-provider-id-token-input-jag-additional-claims=XAA_AUTH_PROVIDER_ID_TOKEN_INPUT_JAG_ADDITIONAL_CLAIMS)
        [--allowed-scopes=[ALLOWED_SCOPES,...]]
        [--blocked-scopes=[BLOCKED_SCOPES,...]] [--description=DESCRIPTION]
        [--labels=[LABELS,...]] [--location=LOCATION] [--request-id=REQUEST_ID]
        [--workload-ids=[WORKLOAD_IDS,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Group | Description |
| --- | --- | --- | --- | --- |
| `gcloud agent-identity auth-providers create` | `AUTH_PROVIDER` | POSITIONAL ARGUMENTS | This must be specified. | ID of the authProvider or fully qualified identifier for the authProvider. |
| `gcloud agent-identity auth-providers create` | `--api-key=API_KEY` | REQUIRED FLAGS | This must be specified. / At most one of these can be specified: / Configuration for API key authentication. | The API key for this auth provider. |
| `gcloud agent-identity auth-providers create` | `--connector-reference-auth-provider=CONNECTOR_REFERENCE_AUTH_PROVIDER` | REQUIRED FLAGS | This must be specified. / At most one of these can be specified: / Configuration parameters for the Connector Reference auth provider. | The name of the referenced connector. |
| `gcloud agent-identity auth-providers create` | `--connector-reference-auth-provider-authorization-details=CONNECTOR_REFERENCE_AUTH_PROVIDER_AUTHORIZATION_DETAILS` | REQUIRED FLAGS | This must be specified. / At most one of these can be specified: / Configuration parameters for the Connector Reference auth provider. | Rich Authorization Requests (RFC 9396) detailing targeted OAuth resources/scopes, formatted as a JSON array of JSON objects. |
| `gcloud agent-identity auth-providers create` | `--three-legged-oauth-authorization-url=THREE_LEGGED_OAUTH_AUTHORIZATION_URL` | REQUIRED FLAGS | This must be specified. / At most one of these can be specified: / Configuration for 3-legged OAuth (3LO) authentication. | The authorization endpoint to send users to for consenting to delegate to the agent. |
| `gcloud agent-identity auth-providers create` | `--three-legged-oauth-client-id=THREE_LEGGED_OAUTH_CLIENT_ID` | REQUIRED FLAGS | This must be specified. / At most one of these can be specified: / Configuration for 3-legged OAuth (3LO) authentication. | The client ID of the OAuth client. |
| `gcloud agent-identity auth-providers create` | `--three-legged-oauth-client-secret=THREE_LEGGED_OAUTH_CLIENT_SECRET` | REQUIRED FLAGS | This must be specified. / At most one of these can be specified: / Configuration for 3-legged OAuth (3LO) authentication. | The client secret of the OAuth client. |
| `gcloud agent-identity auth-providers create` | `--three-legged-oauth-default-continue-uri=THREE_LEGGED_OAUTH_DEFAULT_CONTINUE_URI` | REQUIRED FLAGS | This must be specified. / At most one of these can be specified: / Configuration for 3-legged OAuth (3LO) authentication. | The default continue URI for the 3LO flow, used when no continue URI is provided in the RetrieveCredentials request. |
| `gcloud agent-identity auth-providers create` | `--three-legged-oauth-enable-pkce` | REQUIRED FLAGS | This must be specified. / At most one of these can be specified: / Configuration for 3-legged OAuth (3LO) authentication. | Enables Proof Key for Code Exchange (PKCE) for the OAuth flow to prevent authorization code interception attacks. |
| `gcloud agent-identity auth-providers create` | `--three-legged-oauth-token-url=THREE_LEGGED_OAUTH_TOKEN_URL` | REQUIRED FLAGS | This must be specified. / At most one of these can be specified: / Configuration for 3-legged OAuth (3LO) authentication. | The token endpoint for requesting tokens on behalf of an end user. |
| `gcloud agent-identity auth-providers create` | `--two-legged-oauth-client-id=TWO_LEGGED_OAUTH_CLIENT_ID` | REQUIRED FLAGS | This must be specified. / At most one of these can be specified: / Configuration for 2-legged OAuth (2LO) authentication. | The client ID of the OAuth client. |
| `gcloud agent-identity auth-providers create` | `--two-legged-oauth-client-secret=TWO_LEGGED_OAUTH_CLIENT_SECRET` | REQUIRED FLAGS | This must be specified. / At most one of these can be specified: / Configuration for 2-legged OAuth (2LO) authentication. | The client secret of the OAuth client. |
| `gcloud agent-identity auth-providers create` | `--two-legged-oauth-token-url=TWO_LEGGED_OAUTH_TOKEN_URL` | REQUIRED FLAGS | This must be specified. / At most one of these can be specified: / Configuration for 2-legged OAuth (2LO) authentication. | The token endpoint of the OAuth client. |
| `gcloud agent-identity auth-providers create` | `--xaa-auth-provider-additional-parameters=[XAA_AUTH_PROVIDER_ADDITIONAL_PARAMETERS,...]` | REQUIRED FLAGS | This must be specified. / At most one of these can be specified: / Configuration parameters for the Cross-App Access auth provider. | Additional parameters to be passed to the token endpoint. |
| `gcloud agent-identity auth-providers create` | `--xaa-auth-provider-client-assertion-jwt-id=XAA_AUTH_PROVIDER_CLIENT_ASSERTION_JWT_ID` | REQUIRED FLAGS | This must be specified. / At most one of these can be specified: / Configuration parameters for the Cross-App Access auth provider. / At most one of these can be specified: / Configuration for client ID and client assertion JWT authentication. | The client identifier. |
| `gcloud agent-identity auth-providers create` | `--xaa-auth-provider-client-secret=XAA_AUTH_PROVIDER_CLIENT_SECRET` | REQUIRED FLAGS | This must be specified. / At most one of these can be specified: / Configuration parameters for the Cross-App Access auth provider. / At most one of these can be specified: / Configuration for client ID and client secret authentication. | The client secret. |
| `gcloud agent-identity auth-providers create` | `--xaa-auth-provider-client-secret-id=XAA_AUTH_PROVIDER_CLIENT_SECRET_ID` | REQUIRED FLAGS | This must be specified. / At most one of these can be specified: / Configuration parameters for the Cross-App Access auth provider. / At most one of these can be specified: / Configuration for client ID and client secret authentication. | The client identifier. |
| `gcloud agent-identity auth-providers create` | `--xaa-auth-provider-custom-issuer-token-url=XAA_AUTH_PROVIDER_CUSTOM_ISSUER_TOKEN_URL` | REQUIRED FLAGS | This must be specified. / At most one of these can be specified: / At most one of these can be specified: / Configuration for a custom or third-party authorization server issuer. | The token endpoint of the target OAuth authorization server to retrieve resource tokens. |
| `gcloud agent-identity auth-providers create` | `--xaa-auth-provider-custom-issuer=XAA_AUTH_PROVIDER_CUSTOM_ISSUER` | REQUIRED FLAGS | This must be specified. / At most one of these can be specified: / At most one of these can be specified: / Configuration for a custom or third-party authorization server issuer. | The issuer identifier of the target Authorization Server. |
| `gcloud agent-identity auth-providers create` | `--xaa-auth-provider-id-token-input-jag=XAA_AUTH_PROVIDER_ID_TOKEN_INPUT_JAG` | REQUIRED FLAGS | This must be specified. / At most one of these can be specified: / At most one of these can be specified: / Defines how to process an input ID token to obtain an ID-JAG. / At most one of these can be specified: | ID of the authProvider or fully qualified identifier for the authProvider. |
| `gcloud agent-identity auth-providers create` | `--xaa-auth-provider-id-token-input-jag-additional-claims=XAA_AUTH_PROVIDER_ID_TOKEN_INPUT_JAG_ADDITIONAL_CLAIMS` | REQUIRED FLAGS | This must be specified. / At most one of these can be specified: / At most one of these can be specified: | Optional additional claims to include when fetching an ID-JAG. |
| `gcloud agent-identity auth-providers create` | `--allowed-scopes=[ALLOWED_SCOPES,...]` | OPTIONAL FLAGS | — | List of scopes that are allowed to be requested for this auth provider. |
| `gcloud agent-identity auth-providers create` | `--blocked-scopes=[BLOCKED_SCOPES,...]` | OPTIONAL FLAGS | — | List of scopes that are blocked from being requested for this auth provider. |
| `gcloud agent-identity auth-providers create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | — | Description of the resource. |
| `gcloud agent-identity auth-providers create` | `--labels=[LABELS,...]` | OPTIONAL FLAGS | — | Labels as key-value pairs. |
| `gcloud agent-identity auth-providers create` | `--location=LOCATION` | OPTIONAL FLAGS | — | For resources \[auth\_provider, xaa-auth-provider-id-token-input-jag\], provides fallback value for resource location attribute. |
| `gcloud agent-identity auth-providers create` | `--request-id=REQUEST_ID` | OPTIONAL FLAGS | — | An optional request ID to identify requests. |
| `gcloud agent-identity auth-providers create` | `--workload-ids=[WORKLOAD_IDS,...]` | OPTIONAL FLAGS | — | Identifiers for the agents that will use this auth provider, starting with principal://. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-26) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description, verbatim. Group lists, from the outermost, the conditions that the help gives for the groups an argument is nested in (for example "This must be specified. / At most one of these can be specified:") and the first sentence of the help line that introduces its sub-group (for example "Configuration for 3-legged OAuth (3LO) authentication."): a condition such as "At most one of these" applies to the sub-groups listed under it, and the flags of one sub-group are used together; a flag in REQUIRED FLAGS is required only as those conditions say; sub-groups and the conditions inside each description (such as "must be specified if any of the other arguments in this group are specified") are in the help text. Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs: the example in `gcloud help` passes the API key on the command line (`--api-key=...`), where a real key stays in the shell history and is visible in the process list; the example here reads it from a YAML flags file (`--flags-file=api-key-flags.yaml`, see `gcloud topic flags-file`) that contains the line `--api-key: API_KEY`. The file holds the key in plain text: keep it where only you can read it, do not commit it to a repository, and delete it after use.
- Source inconsistency: the `--workload-ids` description gives the example principal `principal://agents.global.org-${ORG_ID}.system.id.goog/resources/aiplatform/projects/{PROJECT_ID}/locations/{LOCATIONS}/reasoningEngines/{ID}`, while the Agent identity page writes the `projects/` part of the same principal as the project number (`principal://agents.global.org-ORGANIZATION_ID.system.id.goog/resources/aiplatform/projects/PROJECT_NUMBER/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID`, https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity). The help text is kept verbatim; follow the Agent identity page and do not reuse the project ID that you pass to `--project` without checking it. Not in the official docs: take the exact principal of each agent from the agent itself, as `agent-identity-registry/agent-identity.md` in this skill describes, rather than building it by hand.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/agent-identity/auth-providers/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
