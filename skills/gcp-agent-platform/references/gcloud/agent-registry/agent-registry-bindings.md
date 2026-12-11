---
source: https://docs.cloud.google.com/sdk/gcloud/reference/agent-registry/bindings
---

# gcloud agent-registry bindings

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud agent-registry bindings create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CONNECTOR_ID`); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the `create` example passes an auth provider (`.../authProviders/AUTH_PROVIDER_ID`) to `--auth-provider-binding`, the format that the flag description gives: the resource name of an `AuthProvider`, listed by `gcloud agent-identity auth-providers list --location=LOCATION` (Notes); the `create` example passes the placeholders `SOURCE_AGENT_URN` and `TARGET_AGENT_URN` for the agent identifiers: take each from the `agentId` field that `gcloud agent-registry agents list --location=LOCATION` or `agents describe` prints for the registered agent (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud agent-registry bindings create - create a new binding

SYNOPSIS
    gcloud agent-registry bindings create (BINDING : --location=LOCATION)
        --target-identifier=TARGET_IDENTIFIER [--async]
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--request-id=REQUEST_ID] [--source-identifier=SOURCE_IDENTIFIER]
        [--auth-provider-binding=AUTH_PROVIDER_BINDING
          : --auth-provider-binding-continue-uri=AUTH_PROVIDER_BINDING_CONTINUE_URI --auth-provider-binding-scopes=[AUTH_PROVIDER_BINDING_SCOPES,
          ...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a connection between a source agent and a target resource (such as
    another agent, an MCP server, or an endpoint) or associate an agent with an
    auth provider to support delegated permissions.

EXAMPLES
    To create binding 'my-binding' connecting a source reasoning engine to a
    target reasoning engine and an auth provider connector, run:

        $ gcloud agent-registry bindings create my-binding \
            --location=us-central1 \
            --source-identifier=SOURCE_AGENT_URN \
            --target-identifier=TARGET_AGENT_URN \
            --auth-provider-binding=projects/PROJECT_ID/locations/us-central1/authProviders/AUTH_PROVIDER_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Binding resource - Identifier. The resource name of the Binding. Format:
     projects/{project}/locations/{location}/bindings/{binding}. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument binding on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       BINDING
          ID of the binding or fully qualified identifier for the binding.

          To set the binding attribute:
          + provide the argument binding on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the binding resource.

          To set the location attribute:
          + provide the argument binding on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     The target of the Binding.

     This must be specified.

       Arguments for the target type.

       --target-identifier=TARGET_IDENTIFIER
          The identifier of the target Agent, MCP Server, or Endpoint. Format:

          + urn:agent:{publisher}:{namespace}:{name}
          + urn:mcp:{publisher}:{namespace}:{name}
          + urn:endpoint:{publisher}:{namespace}:{name}

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        User-defined description of a Binding. Can have a maximum length of
        2048 characters.

     --display-name=DISPLAY_NAME
        User-defined display name for the Binding. Can have a maximum length of
        63 characters.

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

     The source of the Binding.

     Arguments for the source type.

     --source-identifier=SOURCE_IDENTIFIER
        The identifier of the source Agent. Format:

        * urn:agent:{publisher}:{namespace}:{name}

     Arguments for the binding.

     The AuthProvider of the Binding.

     --auth-provider-binding=AUTH_PROVIDER_BINDING
        The resource name of the target AuthProvider. Format:

        * projects/{project}/locations/{location}/authProviders/{auth_provider}

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --auth-provider-binding-continue-uri=AUTH_PROVIDER_BINDING_CONTINUE_URI
        The continue URI of the AuthProvider. The URI is used to reauthenticate
        the user and finalize the managed OAuth flow.

     --auth-provider-binding-scopes=[AUTH_PROVIDER_BINDING_SCOPES,...]
        The list of OAuth2 scopes of the AuthProvider.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the agentregistry/v1 API. The full documentation for this
    API can be found at: https://docs.cloud.google.com/agent-registry/overview

NOTES
    This variant is also available:

        $ gcloud alpha agent-registry bindings create
```

### gcloud agent-registry bindings delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`BINDING_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud agent-registry bindings delete - delete a binding connection

SYNOPSIS
    gcloud agent-registry bindings delete (BINDING : --location=LOCATION)
        [--async] [--request-id=REQUEST_ID] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Remove an existing binding connection between a source agent and a target
    resource or auth provider.

EXAMPLES
    To delete binding 'BINDING_ID' in location 'us-central1', run:

        $ gcloud agent-registry bindings delete BINDING_ID \
            --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Binding resource - The name of the Binding. Format:
     projects/{project}/locations/{location}/bindings/{binding}. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument binding on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       BINDING
          ID of the binding or fully qualified identifier for the binding.

          To set the binding attribute:
          + provide the argument binding on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the binding resource.

          To set the location attribute:
          + provide the argument binding on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --request-id=REQUEST_ID
        An optional request ID to identify requests. Specify a unique request
        ID so that if you must retry your request, the server will know to
        ignore the request if it has already been completed. The server will
        guarantee that for at least 60 minutes after the first request.

        For example, consider a situation where you make an initial request and
        the request times out. If you make the request again with the same
        request ID, the server can check if original operation with the same
        request ID was received, and if so, will ignore the second request.
        This prevents clients from accidentally creating duplicate commitments.

        The request ID must be a valid UUID with the exception that zero UUID
        is not supported (00000000-0000-0000-0000-000000000000).

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the agentregistry/v1 API. The full documentation for this
    API can be found at: https://docs.cloud.google.com/agent-registry/overview

NOTES
    This variant is also available:

        $ gcloud alpha agent-registry bindings delete
```

### gcloud agent-registry bindings describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`BINDING_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud agent-registry bindings describe - retrieve binding details

SYNOPSIS
    gcloud agent-registry bindings describe (BINDING : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Retrieve configuration info for a specific binding connection between a
    source agent and a target resource or auth provider.

EXAMPLES
    To describe binding 'BINDING_ID' in location 'us-central1', run:

        $ gcloud agent-registry bindings describe BINDING_ID \
            --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Binding resource - The name of the Binding. Format:
     projects/{project}/locations/{location}/bindings/{binding}. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument binding on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       BINDING
          ID of the binding or fully qualified identifier for the binding.

          To set the binding attribute:
          + provide the argument binding on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the binding resource.

          To set the location attribute:
          + provide the argument binding on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the agentregistry/v1 API. The full documentation for this
    API can be found at: https://docs.cloud.google.com/agent-registry/overview

NOTES
    This variant is also available:

        $ gcloud alpha agent-registry bindings describe
```

### gcloud agent-registry bindings fetch-available

Adapted (not in the official docs): in this help text, the `gcloud agent-registry bindings fetch-available` example adds the arguments that the SYNOPSIS requires (`--location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud agent-registry bindings fetch-available - fetch bindings

SYNOPSIS
    gcloud agent-registry bindings fetch-available --location=LOCATION
        [--source-identifier=SOURCE_IDENTIFIER]
        [--target-identifier=TARGET_IDENTIFIER] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    fetch bindings

EXAMPLES
    To fetch all bindings, run:

        $ gcloud agent-registry bindings fetch-available --location=LOCATION --project=PROJECT_ID

REQUIRED FLAGS
     Location resource - The parent, in the format
     projects/{project}/locations/{location}. This represents a Cloud resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --location=LOCATION
          ID of the location or fully qualified identifier for the location.

          To set the location attribute:
          + provide the argument --location on the command line.

FLAGS
     --source-identifier=SOURCE_IDENTIFIER
        The identifier of the source Agent. Format:

        * urn:agent:{publisher}:{namespace}:{name}

     --target-identifier=TARGET_IDENTIFIER
        The identifier of the target Agent, MCP Server, or Endpoint. Format:

        * urn:agent:{publisher}:{namespace}:{name}
        * urn:mcp:{publisher}:{namespace}:{name}
        * urn:endpoint:{publisher}:{namespace}:{name}

LIST COMMAND FLAGS
     --filter=EXPRESSION
        Apply a Boolean filter EXPRESSION to each resource item to be listed.
        If the expression evaluates True, then that item is listed. For more
        details and examples of filter expressions, run $ gcloud topic filters.
        This flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --limit=LIMIT
        Maximum number of resources to list. The default is unlimited. This
        flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --page-size=PAGE_SIZE
        Some services group resource list output into pages. This flag
        specifies the maximum number of resources per page. The default is
        determined by the service if it supports paging, otherwise it is
        unlimited (no paging). Paging may be applied before or after --filter
        and --limit depending on the service.

     --sort-by=[FIELD,...]
        Comma-separated list of resource field key names to sort by. The
        default order is ascending. Prefix a field with ``~'' for descending
        order on that field. This flag interacts with other flags that are
        applied in this order: --flatten, --sort-by, --filter, --limit.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the agentregistry/v1 API. The full documentation for this
    API can be found at: https://docs.cloud.google.com/agent-registry/overview

NOTES
    This variant is also available:

        $ gcloud alpha agent-registry bindings fetch-available
```

### gcloud agent-registry bindings list

```text
NAME
    gcloud agent-registry bindings list - list bindings

SYNOPSIS
    gcloud agent-registry bindings list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Enumerate connections between source agents and target resources
    (downstream agents, MCP servers, endpoints) or auth providers in a targeted
    location.

EXAMPLES
    To list bindings in location 'us-central1', run:

        $ gcloud agent-registry bindings list --location=us-central1

REQUIRED FLAGS
     Location resource - The project and location to list bindings in. Expected
     format: projects/{project}/locations/{location}. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --location=LOCATION
          ID of the location or fully qualified identifier for the location.

          To set the location attribute:
          + provide the argument --location on the command line.

LIST COMMAND FLAGS
     --filter=EXPRESSION
        Apply a Boolean filter EXPRESSION to each resource item to be listed.
        If the expression evaluates True, then that item is listed. For more
        details and examples of filter expressions, run $ gcloud topic filters.
        This flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --limit=LIMIT
        Maximum number of resources to list. The default is unlimited. This
        flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --page-size=PAGE_SIZE
        Some services group resource list output into pages. This flag
        specifies the maximum number of resources per page. The default is
        determined by the service if it supports paging, otherwise it is
        unlimited (no paging). Paging may be applied before or after --filter
        and --limit depending on the service.

     --sort-by=[FIELD,...]
        Comma-separated list of resource field key names to sort by. The
        default order is ascending. Prefix a field with ``~'' for descending
        order on that field. This flag interacts with other flags that are
        applied in this order: --flatten, --sort-by, --filter, --limit.

     --uri
        Print a list of resource URIs instead of the default output, and change
        the command output to a list of URIs. If this flag is used with
        --format, the formatting is applied on this URI list. To display URIs
        alongside other keys instead, use the uri() transform.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the agentregistry/v1 API. The full documentation for this
    API can be found at: https://docs.cloud.google.com/agent-registry/overview

NOTES
    This variant is also available:

        $ gcloud alpha agent-registry bindings list
```

### gcloud agent-registry bindings update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`BINDING_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud agent-registry bindings update - modify binding parameters

SYNOPSIS
    gcloud agent-registry bindings update (BINDING : --location=LOCATION)
        [--async] [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--request-id=REQUEST_ID]
        [--auth-provider-binding=AUTH_PROVIDER_BINDING
          --auth-provider-binding-continue-uri=AUTH_PROVIDER_BINDING_CONTINUE_URI --clear-auth-provider-binding --auth-provider-binding-scopes=[AUTH_PROVIDER_BINDING_SCOPES,
          ...]
          | --add-auth-provider-binding-scopes=[ADD_AUTH_PROVIDER_BINDING_SCOPES,
          ...] --clear-auth-provider-binding-scopes
          | --remove-auth-provider-binding-scopes=[REMOVE_AUTH_PROVIDER_BINDING_SCOPES,
          ...]] [--clear-source --source-identifier=SOURCE_IDENTIFIER]
        [--clear-target --target-identifier=TARGET_IDENTIFIER]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update properties on a binding connecting a source agent to a target
    resource or auth provider.

EXAMPLES
    To update display name of binding 'BINDING_ID' in location 'us-central1',
    run:

        $ gcloud agent-registry bindings update BINDING_ID \
            --location=us-central1 --display-name="Updated Binding Name" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Binding resource - Identifier. The resource name of the Binding. Format:
     projects/{project}/locations/{location}/bindings/{binding}. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument binding on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       BINDING
          ID of the binding or fully qualified identifier for the binding.

          To set the binding attribute:
          + provide the argument binding on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the binding resource.

          To set the location attribute:
          + provide the argument binding on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        User-defined description of a Binding. Can have a maximum length of
        2048 characters.

     --display-name=DISPLAY_NAME
        User-defined display name for the Binding. Can have a maximum length of
        63 characters.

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

     Arguments for the binding.

     The AuthProvider of the Binding.

     --auth-provider-binding=AUTH_PROVIDER_BINDING
        The resource name of the target AuthProvider. Format:

        * projects/{project}/locations/{location}/authProviders/{auth_provider}

     --auth-provider-binding-continue-uri=AUTH_PROVIDER_BINDING_CONTINUE_URI
        The continue URI of the AuthProvider. The URI is used to reauthenticate
        the user and finalize the managed OAuth flow.

     --clear-auth-provider-binding
        Set binding.authProviderBinding back to default value.

     Update auth_provider_binding_scopes.

     At most one of these can be specified:

       --auth-provider-binding-scopes=[AUTH_PROVIDER_BINDING_SCOPES,...]
          Set auth_provider_binding_scopes to new value.

       Or at least one of these can be specified:

         --add-auth-provider-binding-scopes=[ADD_AUTH_PROVIDER_BINDING_SCOPES,...]
            Add new value to auth_provider_binding_scopes list.

         At most one of these can be specified:

           --clear-auth-provider-binding-scopes
              Clear auth_provider_binding_scopes value and set to empty list.

           --remove-auth-provider-binding-scopes=[REMOVE_AUTH_PROVIDER_BINDING_SCOPES,...]
              Remove existing value from auth_provider_binding_scopes list.

     The source of the Binding.

     --clear-source
        Set binding.source back to default value.

     Arguments for the source type.

     --source-identifier=SOURCE_IDENTIFIER
        The identifier of the source Agent. Format:

        * urn:agent:{publisher}:{namespace}:{name}

     The target of the Binding.

     --clear-target
        Set binding.target back to default value.

     Arguments for the target type.

     --target-identifier=TARGET_IDENTIFIER
        The identifier of the target Agent, MCP Server, or Endpoint. Format:

        * urn:agent:{publisher}:{namespace}:{name}
        * urn:mcp:{publisher}:{namespace}:{name}
        * urn:endpoint:{publisher}:{namespace}:{name}

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the agentregistry/v1 API. The full documentation for this
    API can be found at: https://docs.cloud.google.com/agent-registry/overview

NOTES
    This variant is also available:

        $ gcloud alpha agent-registry bindings update
```

### gcloud alpha agent-registry bindings create

```text
NAME
    gcloud alpha agent-registry bindings create - create a new binding

SYNOPSIS
    gcloud alpha agent-registry bindings create (BINDING : --location=LOCATION)
        --target-identifier=TARGET_IDENTIFIER [--async]
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--request-id=REQUEST_ID] [--source-identifier=SOURCE_IDENTIFIER]
        [--auth-provider-binding=AUTH_PROVIDER_BINDING
          : --auth-provider-binding-continue-uri=AUTH_PROVIDER_BINDING_CONTINUE_URI --auth-provider-binding-scopes=[AUTH_PROVIDER_BINDING_SCOPES,
          ...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha agent-registry bindings delete

```text
NAME
    gcloud alpha agent-registry bindings delete - delete a binding connection

SYNOPSIS
    gcloud alpha agent-registry bindings delete (BINDING : --location=LOCATION)
        [--async] [--request-id=REQUEST_ID] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha agent-registry bindings describe

```text
NAME
    gcloud alpha agent-registry bindings describe - retrieve binding details

SYNOPSIS
    gcloud alpha agent-registry bindings describe
        (BINDING : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha agent-registry bindings fetch-available

```text
NAME
    gcloud alpha agent-registry bindings fetch-available - fetch bindings

SYNOPSIS
    gcloud alpha agent-registry bindings fetch-available --location=LOCATION
        [--source-identifier=SOURCE_IDENTIFIER]
        [--target-identifier=TARGET_IDENTIFIER] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha agent-registry bindings list

```text
NAME
    gcloud alpha agent-registry bindings list - list bindings

SYNOPSIS
    gcloud alpha agent-registry bindings list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha agent-registry bindings update

```text
NAME
    gcloud alpha agent-registry bindings update - modify binding parameters

SYNOPSIS
    gcloud alpha agent-registry bindings update (BINDING : --location=LOCATION)
        [--async] [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--request-id=REQUEST_ID]
        [--auth-provider-binding=AUTH_PROVIDER_BINDING
          --auth-provider-binding-continue-uri=AUTH_PROVIDER_BINDING_CONTINUE_URI --clear-auth-provider-binding --auth-provider-binding-scopes=[AUTH_PROVIDER_BINDING_SCOPES,
          ...]
          | --add-auth-provider-binding-scopes=[ADD_AUTH_PROVIDER_BINDING_SCOPES,
          ...] --clear-auth-provider-binding-scopes
          | --remove-auth-provider-binding-scopes=[REMOVE_AUTH_PROVIDER_BINDING_SCOPES,
          ...]] [--clear-source --source-identifier=SOURCE_IDENTIFIER]
        [--clear-target --target-identifier=TARGET_IDENTIFIER]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud agent-registry bindings create` | `BINDING` | POSITIONAL ARGUMENTS | ID of the binding or fully qualified identifier for the binding. |
| `gcloud agent-registry bindings create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the binding resource. |
| `gcloud agent-registry bindings create` | `--target-identifier=TARGET_IDENTIFIER` | REQUIRED FLAGS | The identifier of the target Agent, MCP Server, or Endpoint. |
| `gcloud agent-registry bindings create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud agent-registry bindings create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | User-defined description of a Binding. |
| `gcloud agent-registry bindings create` | `--display-name=DISPLAY_NAME` | OPTIONAL FLAGS | User-defined display name for the Binding. |
| `gcloud agent-registry bindings create` | `--request-id=REQUEST_ID` | OPTIONAL FLAGS | An optional request ID to identify requests. |
| `gcloud agent-registry bindings create` | `--source-identifier=SOURCE_IDENTIFIER` | OPTIONAL FLAGS | The identifier of the source Agent. |
| `gcloud agent-registry bindings create` | `--auth-provider-binding=AUTH_PROVIDER_BINDING` | OPTIONAL FLAGS | The resource name of the target AuthProvider. |
| `gcloud agent-registry bindings create` | `--auth-provider-binding-continue-uri=AUTH_PROVIDER_BINDING_CONTINUE_URI` | OPTIONAL FLAGS | The continue URI of the AuthProvider. |
| `gcloud agent-registry bindings create` | `--auth-provider-binding-scopes=[AUTH_PROVIDER_BINDING_SCOPES,...]` | OPTIONAL FLAGS | The list of OAuth2 scopes of the AuthProvider. |
| `gcloud agent-registry bindings delete` | `BINDING` | POSITIONAL ARGUMENTS | ID of the binding or fully qualified identifier for the binding. |
| `gcloud agent-registry bindings delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the binding resource. |
| `gcloud agent-registry bindings delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud agent-registry bindings delete` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud agent-registry bindings describe` | `BINDING` | POSITIONAL ARGUMENTS | ID of the binding or fully qualified identifier for the binding. |
| `gcloud agent-registry bindings describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the binding resource. |
| `gcloud agent-registry bindings fetch-available` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud agent-registry bindings fetch-available` | `--source-identifier=SOURCE_IDENTIFIER` | FLAGS | The identifier of the source Agent. |
| `gcloud agent-registry bindings fetch-available` | `--target-identifier=TARGET_IDENTIFIER` | FLAGS | The identifier of the target Agent, MCP Server, or Endpoint. |
| `gcloud agent-registry bindings fetch-available` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud agent-registry bindings fetch-available` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud agent-registry bindings fetch-available` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud agent-registry bindings fetch-available` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud agent-registry bindings list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud agent-registry bindings list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud agent-registry bindings list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud agent-registry bindings list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud agent-registry bindings list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud agent-registry bindings list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud agent-registry bindings update` | `BINDING` | POSITIONAL ARGUMENTS | ID of the binding or fully qualified identifier for the binding. |
| `gcloud agent-registry bindings update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the binding resource. |
| `gcloud agent-registry bindings update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud agent-registry bindings update` | `--description=DESCRIPTION` | FLAGS | User-defined description of a Binding. |
| `gcloud agent-registry bindings update` | `--display-name=DISPLAY_NAME` | FLAGS | User-defined display name for the Binding. |
| `gcloud agent-registry bindings update` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud agent-registry bindings update` | `--auth-provider-binding=AUTH_PROVIDER_BINDING` | FLAGS | The resource name of the target AuthProvider. |
| `gcloud agent-registry bindings update` | `--auth-provider-binding-continue-uri=AUTH_PROVIDER_BINDING_CONTINUE_URI` | FLAGS | The continue URI of the AuthProvider. |
| `gcloud agent-registry bindings update` | `--clear-auth-provider-binding` | FLAGS | Set binding.authProviderBinding back to default value. |
| `gcloud agent-registry bindings update` | `--auth-provider-binding-scopes=[AUTH_PROVIDER_BINDING_SCOPES,...]` | FLAGS | Set auth\_provider\_binding\_scopes to new value. |
| `gcloud agent-registry bindings update` | `--add-auth-provider-binding-scopes=[ADD_AUTH_PROVIDER_BINDING_SCOPES,...]` | FLAGS | Add new value to auth\_provider\_binding\_scopes list. |
| `gcloud agent-registry bindings update` | `--clear-auth-provider-binding-scopes` | FLAGS | Clear auth\_provider\_binding\_scopes value and set to empty list. |
| `gcloud agent-registry bindings update` | `--remove-auth-provider-binding-scopes=[REMOVE_AUTH_PROVIDER_BINDING_SCOPES,...]` | FLAGS | Remove existing value from auth\_provider\_binding\_scopes list. |
| `gcloud agent-registry bindings update` | `--clear-source` | FLAGS | Set binding.source back to default value. |
| `gcloud agent-registry bindings update` | `--source-identifier=SOURCE_IDENTIFIER` | FLAGS | The identifier of the source Agent. |
| `gcloud agent-registry bindings update` | `--clear-target` | FLAGS | Set binding.target back to default value. |
| `gcloud agent-registry bindings update` | `--target-identifier=TARGET_IDENTIFIER` | FLAGS | The identifier of the target Agent, MCP Server, or Endpoint. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-26) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`BINDING_ID`, `CONNECTOR_ID`), also in their descriptions.
- Corrected from the official docs (examples that give only the command): the example of `gcloud agent-registry bindings fetch-available` (added: `--location=LOCATION`) in `gcloud help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Corrected from the official docs: the `create` example in `gcloud help` passes `--auth-provider-binding=projects/my-project/locations/us-central1/connectors/my-connector`, but the `--auth-provider-binding` description on this page gives the format `projects/{project}/locations/{location}/authProviders/{auth_provider}`, and so does the `authProvider` field of `AuthProviderBinding` in the Agent Registry API (Discovery document `agentregistry` v1, https://agentregistry.googleapis.com/$discovery/rest?version=v1, retrieved 2026-11-14; "Required. The resource name of the target AuthProvider."). Auth providers are the `authProviders` resources of the Agent Identity API (`gcloud agent-identity auth-providers`), while the `connectors` of `gcloud alpha agent-identity connectors` belong to a different API collection (`iamconnectors.projects.locations.connectors` in the command definitions of Google Cloud CLI 593.0.0). This page writes `projects/PROJECT_ID/locations/us-central1/authProviders/AUTH_PROVIDER_ID` in the example (Adapted); replace it with the resource name of your auth provider. The sentence before the example ("... and an auth provider connector") is left verbatim: what `--auth-provider-binding` takes is the resource name of an `AuthProvider` in the `authProviders` collection, not a connector of `gcloud alpha agent-identity connectors`; to find it, list the auth providers with `gcloud agent-identity auth-providers list --location=LOCATION` (the `name` field; see [agent-identity-auth-providers-list.md](../agent-identity/agent-identity-auth-providers-list.md)). gcloud 593.0.0 passes the value to the API as a string without checking its format, so a parse check does not tell which form the API accepts.
- Corrected from the official docs: the `create` example in `gcloud help` writes the source and target agent identifiers as `urn:agent:my-agent-1:projects:123:locations:us-central1:aiplatform:reasoningEngines:123` and `urn:agent:my-agent-2:projects:123:locations:us-central1:aiplatform:reasoningEngines:456`. The flag descriptions on this page give only the general form `urn:agent:{publisher}:{namespace}:{name}`; the Agent Registry identifiers page says that "Agent Registry automatically generates agent identifiers during ingestion" and gives the format for Agent Runtime as `urn:agent:projects-PROJECT_NUMBER:projects:PROJECT_NUMBER:locations:REGION:aiplatform:reasoningEngines:AGENT_ID` (https://docs.cloud.google.com/agent-registry/identity-and-identifiers, retrieved 2026-11-26), and the Agent Registry API Discovery document gives the same form in an example of the `searchString` field of `SearchAgentsRequest`, the request of `agents.search` (`urn:agent:projects-123:projects:123:locations:us-central1:aiplatform:reasoningEngines:1234`). The identifiers in the example name agents of a fixed project number (`123`) and fixed Reasoning Engine IDs (`123`, `456`), which `--project=PROJECT_ID` does not change (it sets where the binding is created), so this page writes the placeholders `SOURCE_AGENT_URN` and `TARGET_AGENT_URN` in the example (Adapted). Take each value from the `agentId` field ("Output only. A stable, globally unique identifier for agents.", `Agent` in the Discovery document) of a registered agent, as `gcloud agent-registry agents list --location=LOCATION` or `gcloud agent-registry agents describe AGENT --location=LOCATION` prints it (see [agent-registry-agents.md](./agent-registry-agents.md)).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them); the examples that gave only the command add the SYNOPSIS placeholders (see the Corrected line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/agent-registry/bindings (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
