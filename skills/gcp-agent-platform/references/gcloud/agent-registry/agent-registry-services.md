---
source: https://docs.cloud.google.com/sdk/gcloud/reference/agent-registry/services
---

# gcloud agent-registry services

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud agent-registry services create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud agent-registry services create - register a new service

SYNOPSIS
    gcloud agent-registry services create (SERVICE : --location=LOCATION)
        [--async] [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--interfaces=[protocolBinding=PROTOCOLBINDING],[url=URL]]
        [--request-id=REQUEST_ID]
        [[--agent-spec-type=AGENT_SPEC_TYPE
          : --agent-spec-content=AGENT_SPEC_CONTENT]
          | [--endpoint-spec-type=ENDPOINT_SPEC_TYPE
          : --endpoint-spec-content=ENDPOINT_SPEC_CONTENT]
          | [--mcp-server-spec-type=MCP_SERVER_SPEC_TYPE
          : --mcp-server-spec-content=MCP_SERVER_SPEC_CONTENT]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a writable Service resource to manually register custom or external
    agentic components into the registry. A Service represents an agent, an MCP
    server, or an endpoint that is manually added to your registry. Depending
    on the specification provided, Agent Registry automatically projects this
    Service onto the consumer side as a read-only Agent, McpServer, or Endpoint
    resource for discovery.

EXAMPLES
    To create an agent service with an interface URL and HTTP+JSON binding,
    run:

        $ gcloud agent-registry services create my-service \
            --location=us-central1 --display-name="My Agent Service" \
            --agent-spec-type=no-spec \
            --interfaces="url=https://example.com/api,protocolBinding=http-json" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Service resource - Identifier. The resource name of the Service. Format:
     projects/{project}/locations/{location}/services/{service}. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument service on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SERVICE
          ID of the service or fully qualified identifier for the service.

          To set the service attribute:
          + provide the argument service on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the service resource.

          To set the location attribute:
          + provide the argument service on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        User-defined description of an Service. Can have a maximum length of
        2048 characters.

     --display-name=DISPLAY_NAME
        User-defined display name for the Service. Can have a maximum length of
        63 characters.

     --interfaces=[protocolBinding=PROTOCOLBINDING],[url=URL]
        The connection details for the Service.

         protocolBinding
            The protocol binding of the interface.

         url
            The destination URL.

        Shorthand Example:

            --interfaces=protocolBinding=string,url=string --interfaces=protocolBinding=string,url=string

        JSON Example:

            --interfaces='[{"protocolBinding": "string", "url": "string"}]'

        File Example:

            --interfaces=path_to_file.(yaml|json)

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

     Arguments for the spec.

     At most one of these can be specified:

       The spec of the agent.

       --agent-spec-type=AGENT_SPEC_TYPE
          The type of the agent spec content. AGENT_SPEC_TYPE must be one of:

           a2a-agent-card
              The content is an A2A Agent Card following the A2A specification.
              The interfaces field must be empty.
           no-spec
              There is no spec for the Agent. The content field must be empty.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --agent-spec-content=AGENT_SPEC_CONTENT
          The content of the Agent spec in the JSON format. This payload is
          validated against the schema for the specified type. The content size
          is limited to 10KB.

       The spec of the endpoint.

       --endpoint-spec-type=ENDPOINT_SPEC_TYPE
          The type of the endpoint spec content. ENDPOINT_SPEC_TYPE must be
          (only one value is supported):

           no-spec
              There is no spec for the Endpoint. The content field must be
              empty.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --endpoint-spec-content=ENDPOINT_SPEC_CONTENT
          The content of the endpoint spec. Reserved for future use.

       The spec of the MCP Server.

       --mcp-server-spec-type=MCP_SERVER_SPEC_TYPE
          The type of the MCP Server spec content. MCP_SERVER_SPEC_TYPE must be
          one of:

           no-spec
              There is no spec for the MCP Server. The content field must be
              empty.
           tool-spec
              The content is a MCP Tool Spec following the One MCP
              specification. The payload is the same as the tools/list
              response.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --mcp-server-spec-content=MCP_SERVER_SPEC_CONTENT
          The content of the MCP Server spec. This payload is validated against
          the schema for the specified type. The content size is limited to
          10KB.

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

        $ gcloud alpha agent-registry services create
```

### gcloud agent-registry services delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SERVICE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud agent-registry services delete - remove a registered service

SYNOPSIS
    gcloud agent-registry services delete (SERVICE : --location=LOCATION)
        [--async] [--request-id=REQUEST_ID] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a specific service from the registry.

EXAMPLES
    To delete service 'SERVICE_ID' in location 'us-central1', run:

        $ gcloud agent-registry services delete SERVICE_ID \
            --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Service resource - The name of the Service. Format:
     projects/{project}/locations/{location}/services/{service}. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument service on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SERVICE
          ID of the service or fully qualified identifier for the service.

          To set the service attribute:
          + provide the argument service on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the service resource.

          To set the location attribute:
          + provide the argument service on the command line with a fully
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

        $ gcloud alpha agent-registry services delete
```

### gcloud agent-registry services describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SERVICE_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud agent-registry services describe - get details of a registered
        service

SYNOPSIS
    gcloud agent-registry services describe (SERVICE : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Retrieve metadata and configuration info for a single writable Service
    resource used to manually register custom or external agentic components
    (agents, MCP servers, or endpoints) into the registry.

EXAMPLES
    To describe service 'SERVICE_ID' in location 'us-central1', run:

        $ gcloud agent-registry services describe SERVICE_ID \
            --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Service resource - The name of the Service. Format:
     projects/{project}/locations/{location}/services/{service}. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument service on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SERVICE
          ID of the service or fully qualified identifier for the service.

          To set the service attribute:
          + provide the argument service on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the service resource.

          To set the location attribute:
          + provide the argument service on the command line with a fully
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

        $ gcloud alpha agent-registry services describe
```

### gcloud agent-registry services list

```text
NAME
    gcloud agent-registry services list - list registered services

SYNOPSIS
    gcloud agent-registry services list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Enumerate all writable Service resources used to manually register custom
    or external agentic components (agents, MCP servers, or endpoints) into the
    registry.

EXAMPLES
    To list all manually registered services in location 'us-central1', run:

        $ gcloud agent-registry services list --location=us-central1

REQUIRED FLAGS
     Location resource - The project and location to list services in. Expected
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

        $ gcloud alpha agent-registry services list
```

### gcloud agent-registry services update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SERVICE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud agent-registry services update - modify service parameters

SYNOPSIS
    gcloud agent-registry services update (SERVICE : --location=LOCATION)
        [--async] [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--request-id=REQUEST_ID]
        [--agent-spec-content=AGENT_SPEC_CONTENT
          | --endpoint-spec-content=ENDPOINT_SPEC_CONTENT
          | --mcp-server-spec-content=MCP_SERVER_SPEC_CONTENT]
        [--interfaces=[protocolBinding=PROTOCOLBINDING],[url=URL]
          | --add-interfaces=[protocolBinding=PROTOCOLBINDING],[url=URL]
          --clear-interfaces
          | --remove-interfaces=[protocolBinding=PROTOCOLBINDING],[url=URL]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update properties on a writable Service resource representing a manually
    registered agentic component (agent, MCP server, or endpoint).

EXAMPLES
    To update the display name of service 'SERVICE_ID' in location
    'us-central1', run:

        $ gcloud agent-registry services update SERVICE_ID \
            --location=us-central1 --display-name="New Display Name" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Service resource - Identifier. The resource name of the Service. Format:
     projects/{project}/locations/{location}/services/{service}. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument service on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SERVICE
          ID of the service or fully qualified identifier for the service.

          To set the service attribute:
          + provide the argument service on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the service resource.

          To set the location attribute:
          + provide the argument service on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        User-defined description of an Service. Can have a maximum length of
        2048 characters.

     --display-name=DISPLAY_NAME
        User-defined display name for the Service. Can have a maximum length of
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

     Arguments for the spec.

     At most one of these can be specified:

       The spec of the agent.

       --agent-spec-content=AGENT_SPEC_CONTENT
          The content of the Agent spec in the JSON format. This payload is
          validated against the schema for the specified type. The content size
          is limited to 10KB.

       The spec of the endpoint.

       --endpoint-spec-content=ENDPOINT_SPEC_CONTENT
          The content of the endpoint spec. Reserved for future use.

       The spec of the MCP Server.

       --mcp-server-spec-content=MCP_SERVER_SPEC_CONTENT
          The content of the MCP Server spec. This payload is validated against
          the schema for the specified type. The content size is limited to
          10KB.

     Update interfaces.

     At most one of these can be specified:

       --interfaces=[protocolBinding=PROTOCOLBINDING],[url=URL]
          Set interfaces to new value. The connection details for the Service.

           protocolBinding
              The protocol binding of the interface.

           url
              The destination URL.

          Shorthand Example:

              --interfaces=protocolBinding=string,url=string --interfaces=protocolBinding=string,url=string

          JSON Example:

              --interfaces='[{"protocolBinding": "string", "url": "string"}]'

          File Example:

              --interfaces=path_to_file.(yaml|json)

       Or at least one of these can be specified:

         --add-interfaces=[protocolBinding=PROTOCOLBINDING],[url=URL]
            Add new value to interfaces list. The connection details for the
            Service.

             protocolBinding
                The protocol binding of the interface.

             url
                The destination URL.

            Shorthand Example:

                --add-interfaces=protocolBinding=string,url=string --add-interfaces=protocolBinding=string,url=string

            JSON Example:

                --add-interfaces='[{"protocolBinding": "string", "url": "string"}]'

            File Example:

                --add-interfaces=path_to_file.(yaml|json)

         At most one of these can be specified:

           --clear-interfaces
              Clear interfaces value and set to empty list.

           --remove-interfaces=[protocolBinding=PROTOCOLBINDING],[url=URL]
              Remove existing value from interfaces list. The connection
              details for the Service.

               protocolBinding
                  The protocol binding of the interface.

               url
                  The destination URL.

              Shorthand Example:

                  --remove-interfaces=protocolBinding=string,url=string --remove-interfaces=protocolBinding=string,url=string

              JSON Example:

                  --remove-interfaces='[{"protocolBinding": "string", "url": "string"}]'

              File Example:

                  --remove-interfaces=path_to_file.(yaml|json)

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

        $ gcloud alpha agent-registry services update
```

### gcloud alpha agent-registry services create

```text
NAME
    gcloud alpha agent-registry services create - register a new service

SYNOPSIS
    gcloud alpha agent-registry services create (SERVICE : --location=LOCATION)
        [--async] [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--interfaces=[protocolBinding=PROTOCOLBINDING],[url=URL]]
        [--request-id=REQUEST_ID]
        [[--agent-spec-type=AGENT_SPEC_TYPE
          : --agent-spec-content=AGENT_SPEC_CONTENT]
          | [--endpoint-spec-type=ENDPOINT_SPEC_TYPE
          : --endpoint-spec-content=ENDPOINT_SPEC_CONTENT]
          | [--mcp-server-spec-type=MCP_SERVER_SPEC_TYPE
          : --mcp-server-spec-content=MCP_SERVER_SPEC_CONTENT]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha agent-registry services delete

```text
NAME
    gcloud alpha agent-registry services delete - remove a registered service

SYNOPSIS
    gcloud alpha agent-registry services delete (SERVICE : --location=LOCATION)
        [--async] [--request-id=REQUEST_ID] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha agent-registry services describe

```text
NAME
    gcloud alpha agent-registry services describe - get details of a registered
        service

SYNOPSIS
    gcloud alpha agent-registry services describe
        (SERVICE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha agent-registry services list

```text
NAME
    gcloud alpha agent-registry services list - list registered services

SYNOPSIS
    gcloud alpha agent-registry services list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha agent-registry services update

```text
NAME
    gcloud alpha agent-registry services update - modify service parameters

SYNOPSIS
    gcloud alpha agent-registry services update (SERVICE : --location=LOCATION)
        [--async] [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--request-id=REQUEST_ID]
        [--agent-spec-content=AGENT_SPEC_CONTENT
          | --endpoint-spec-content=ENDPOINT_SPEC_CONTENT
          | --mcp-server-spec-content=MCP_SERVER_SPEC_CONTENT]
        [--interfaces=[protocolBinding=PROTOCOLBINDING],[url=URL]
          | --add-interfaces=[protocolBinding=PROTOCOLBINDING],[url=URL]
          --clear-interfaces
          | --remove-interfaces=[protocolBinding=PROTOCOLBINDING],[url=URL]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud agent-registry services create` | `SERVICE` | POSITIONAL ARGUMENTS | ID of the service or fully qualified identifier for the service. |
| `gcloud agent-registry services create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the service resource. |
| `gcloud agent-registry services create` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud agent-registry services create` | `--description=DESCRIPTION` | FLAGS | User-defined description of an Service. |
| `gcloud agent-registry services create` | `--display-name=DISPLAY_NAME` | FLAGS | User-defined display name for the Service. |
| `gcloud agent-registry services create` | `--interfaces=[protocolBinding=PROTOCOLBINDING],[url=URL]` | FLAGS | The connection details for the Service. |
| `gcloud agent-registry services create` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud agent-registry services create` | `--agent-spec-type=AGENT_SPEC_TYPE` | FLAGS | The type of the agent spec content. |
| `gcloud agent-registry services create` | `--agent-spec-content=AGENT_SPEC_CONTENT` | FLAGS | The content of the Agent spec in the JSON format. |
| `gcloud agent-registry services create` | `--endpoint-spec-type=ENDPOINT_SPEC_TYPE` | FLAGS | The type of the endpoint spec content. |
| `gcloud agent-registry services create` | `--endpoint-spec-content=ENDPOINT_SPEC_CONTENT` | FLAGS | The content of the endpoint spec. |
| `gcloud agent-registry services create` | `--mcp-server-spec-type=MCP_SERVER_SPEC_TYPE` | FLAGS | The type of the MCP Server spec content. |
| `gcloud agent-registry services create` | `--mcp-server-spec-content=MCP_SERVER_SPEC_CONTENT` | FLAGS | The content of the MCP Server spec. |
| `gcloud agent-registry services delete` | `SERVICE` | POSITIONAL ARGUMENTS | ID of the service or fully qualified identifier for the service. |
| `gcloud agent-registry services delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the service resource. |
| `gcloud agent-registry services delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud agent-registry services delete` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud agent-registry services describe` | `SERVICE` | POSITIONAL ARGUMENTS | ID of the service or fully qualified identifier for the service. |
| `gcloud agent-registry services describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the service resource. |
| `gcloud agent-registry services list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud agent-registry services list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud agent-registry services list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud agent-registry services list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud agent-registry services list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud agent-registry services list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud agent-registry services update` | `SERVICE` | POSITIONAL ARGUMENTS | ID of the service or fully qualified identifier for the service. |
| `gcloud agent-registry services update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the service resource. |
| `gcloud agent-registry services update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud agent-registry services update` | `--description=DESCRIPTION` | FLAGS | User-defined description of an Service. |
| `gcloud agent-registry services update` | `--display-name=DISPLAY_NAME` | FLAGS | User-defined display name for the Service. |
| `gcloud agent-registry services update` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud agent-registry services update` | `--agent-spec-content=AGENT_SPEC_CONTENT` | FLAGS | The content of the Agent spec in the JSON format. |
| `gcloud agent-registry services update` | `--endpoint-spec-content=ENDPOINT_SPEC_CONTENT` | FLAGS | The content of the endpoint spec. |
| `gcloud agent-registry services update` | `--mcp-server-spec-content=MCP_SERVER_SPEC_CONTENT` | FLAGS | The content of the MCP Server spec. |
| `gcloud agent-registry services update` | `--interfaces=[protocolBinding=PROTOCOLBINDING],[url=URL]` | FLAGS | Set interfaces to new value. |
| `gcloud agent-registry services update` | `--add-interfaces=[protocolBinding=PROTOCOLBINDING],[url=URL]` | FLAGS | Add new value to interfaces list. |
| `gcloud agent-registry services update` | `--clear-interfaces` | FLAGS | Clear interfaces value and set to empty list. |
| `gcloud agent-registry services update` | `--remove-interfaces=[protocolBinding=PROTOCOLBINDING],[url=URL]` | FLAGS | Remove existing value from interfaces list. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-26) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`SERVICE_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/agent-registry/services (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
