---
source: https://docs.cloud.google.com/sdk/gcloud/reference/apihub/locations
---

# gcloud apihub locations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud apihub locations configure-and-deploy-server

Adapted (not in the official docs): in this help text, the `configure-and-deploy-server` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apihub locations configure-and-deploy-server - configure and deploy
        an API Hub server

SYNOPSIS
    gcloud apihub locations configure-and-deploy-server LOCATION
        ([--apigee-x-environment=APIGEE_X_ENVIRONMENT
          --apigee-x-proxy=APIGEE_X_PROXY
          --apigee-x-target-project=APIGEE_X_TARGET_PROJECT
          : --apigee-x-proxy-description=APIGEE_X_PROXY_DESCRIPTION
          --apigee-x-proxy-display-name=APIGEE_X_PROXY_DISPLAY_NAME])
        ((--mcp-tools=[description=DESCRIPTION],
          [operation=OPERATION],[tool-id=TOOL-ID]
          | --mcp-tools-from-file=MCP_TOOLS_FROM_FILE)) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Configures and deploys an API Hub server in the specified location. If a
    server with the same target identity already exists, this command
    overwrites it by creating a new revision; all existing tools are replaced.

    Currently only MCP (Model Context Protocol) servers on Apigee X are
    supported.

EXAMPLES
    To deploy an MCP server with a single tool on Apigee X:

        $ gcloud apihub locations configure-and-deploy-server us-central1 \
            --project=PROJECT_ID \
            --mcp-tools='tool-id=greet,description=Greet the
         user,operation=projects/PROJECT_ID/locations/us-central1/apis/hello/versions/v1/operations/greet' --apigee-x-environment=eval \
            --apigee-x-proxy=mcp-discovery-server \
            --apigee-x-target-project=my-apigee-project

    To deploy with a tools spec file (required for tools that reference an HTTP
    operation by spec + path + method):

        $ gcloud apihub locations configure-and-deploy-server us-central1 \
            --project=PROJECT_ID --mcp-tools-from-file=tools.yaml \
            --apigee-x-environment=eval \
            --apigee-x-proxy=mcp-discovery-server \
            --apigee-x-target-project=my-apigee-project

    If any flag value contains a comma, use the alternate delimiter syntax
    ^DELIM^value (see gcloud topic escaping). For example:

        $ gcloud apihub locations configure-and-deploy-server us-central1 \
            --project=PROJECT_ID \
            --mcp-tools='^|^tool-id=lookup|description=Lookup by id, name,
         or
         email|operation=projects/PROJECT_ID/locations/us-central1/apis/users/versions/v1/operations/lookup' --apigee-x-environment=eval \
            --apigee-x-proxy=mcp-discovery-server \
            --apigee-x-target-project=my-apigee-project

POSITIONAL ARGUMENTS
     Location resource - The location in which to configure and deploy the
     server. Format: projects/{project}/locations/{location}. This represents a
     Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument location on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       LOCATION
          ID of the location or fully qualified identifier for the location.

          To set the location attribute:
          + provide the argument location on the command line.

REQUIRED FLAGS
     Deployment target runtime. Exactly one target must be specified.

     This must be specified.

       Apigee X runtime target.

       --apigee-x-environment=APIGEE_X_ENVIRONMENT
          The specific Apigee X environment where the server will be deployed.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --apigee-x-proxy=APIGEE_X_PROXY
          Name identifying the proxy resource in Apigee X. Standard
          alphanumeric format (e.g. "mcp-discovery-server").

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --apigee-x-target-project=APIGEE_X_TARGET_PROJECT
          The runtime project that hosts the Apigee X organization. This must
          be one of the runtime projects attached to the API Hub host project.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --apigee-x-proxy-description=APIGEE_X_PROXY_DESCRIPTION
          Description for the deployed proxy revision in Apigee X.

       --apigee-x-proxy-display-name=APIGEE_X_PROXY_DISPLAY_NAME
          Display name for the deployed proxy revision in Apigee X.

     Server protocol configuration. Exactly one server type must be specified.

     This must be specified.

       MCP (Model Context Protocol) server configuration. Provide either
       --mcp-tools (one or more) or --mcp-tools-from-file.

       Exactly one of these must be specified:

         --mcp-tools=[description=DESCRIPTION],[operation=OPERATION],[tool-id=TOOL-ID]
            A tool to expose on the MCP server. Repeatable. Each value is a
            comma-separated dict with keys:

            - tool-id (required) Unique identifier for the tool.
            - description (required) What the tool does.
            - operation (required) Full API Hub operation resource name, e.g.
              projects/{project}/locations/
              {location}/apis/{api}/versions/{version}/ operations/{operation}.

            For tools that reference an operation by spec + path + method, use
            --mcp-tools-from-file instead (this flag cannot express the
            http_operation oneof arm).

         --mcp-tools-from-file=MCP_TOOLS_FROM_FILE
            Path to a YAML or JSON file containing a list of MCP tools. Each
            list item maps 1:1 to a tool, with keys:

            - tool_id (required)
            - description (required)
            - Exactly one of:
              o operation: full API Hub operation resource name
              o http_operation: { spec, path, method }

              where method is one of GET, PUT, POST, DELETE, OPTIONS, HEAD,
              PATCH, TRACE.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the apihub/v1 API. The full documentation for this API
    can be found at:
    https://cloud.google.com/apigee/docs/api-hub/what-is-api-hub

NOTES
    This variant is also available:

        $ gcloud alpha apihub locations configure-and-deploy-server
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud apihub locations configure-and-deploy-server us-central1 \
    --project=PROJECT_ID \
    --mcp-tools='tool-id=greet,description=Greet the user,operation=projects/PROJECT_ID/locations/us-central1/apis/hello/versions/v1/operations/greet' \
    --apigee-x-environment=eval \
    --apigee-x-proxy=mcp-discovery-server \
    --apigee-x-target-project=my-apigee-project

gcloud apihub locations configure-and-deploy-server us-central1 \
    --project=PROJECT_ID \
    --mcp-tools='^|^tool-id=lookup|description=Lookup by id, name, or email|operation=projects/PROJECT_ID/locations/us-central1/apis/users/versions/v1/operations/lookup' \
    --apigee-x-environment=eval \
    --apigee-x-proxy=mcp-discovery-server \
    --apigee-x-target-project=my-apigee-project
```

### gcloud alpha apihub locations configure-and-deploy-server

```text
NAME
    gcloud alpha apihub locations configure-and-deploy-server - configure and
        deploy an API Hub server

SYNOPSIS
    gcloud alpha apihub locations configure-and-deploy-server LOCATION
        ([--apigee-x-environment=APIGEE_X_ENVIRONMENT
          --apigee-x-proxy=APIGEE_X_PROXY
          --apigee-x-target-project=APIGEE_X_TARGET_PROJECT
          : --apigee-x-proxy-description=APIGEE_X_PROXY_DESCRIPTION
          --apigee-x-proxy-display-name=APIGEE_X_PROXY_DISPLAY_NAME])
        ((--mcp-tools=[description=DESCRIPTION],
          [operation=OPERATION],[tool-id=TOOL-ID]
          | --mcp-tools-from-file=MCP_TOOLS_FROM_FILE)) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud apihub locations configure-and-deploy-server` | `LOCATION` | POSITIONAL ARGUMENTS | ID of the location or fully qualified identifier for the location. |
| `gcloud apihub locations configure-and-deploy-server` | `--apigee-x-environment=APIGEE_X_ENVIRONMENT` | REQUIRED FLAGS | The specific Apigee X environment where the server will be deployed. |
| `gcloud apihub locations configure-and-deploy-server` | `--apigee-x-proxy=APIGEE_X_PROXY` | REQUIRED FLAGS | Name identifying the proxy resource in Apigee X. |
| `gcloud apihub locations configure-and-deploy-server` | `--apigee-x-target-project=APIGEE_X_TARGET_PROJECT` | REQUIRED FLAGS | The runtime project that hosts the Apigee X organization. |
| `gcloud apihub locations configure-and-deploy-server` | `--apigee-x-proxy-description=APIGEE_X_PROXY_DESCRIPTION` | REQUIRED FLAGS | Description for the deployed proxy revision in Apigee X. |
| `gcloud apihub locations configure-and-deploy-server` | `--apigee-x-proxy-display-name=APIGEE_X_PROXY_DISPLAY_NAME` | REQUIRED FLAGS | Display name for the deployed proxy revision in Apigee X. |
| `gcloud apihub locations configure-and-deploy-server` | `--mcp-tools=[description=DESCRIPTION],[operation=OPERATION],[tool-id=TOOL-ID]` | REQUIRED FLAGS | A tool to expose on the MCP server. |
| `gcloud apihub locations configure-and-deploy-server` | `--mcp-tools-from-file=MCP_TOOLS_FROM_FILE` | REQUIRED FLAGS | Path to a YAML or JSON file containing a list of MCP tools. |
| `gcloud apihub locations configure-and-deploy-server` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-30); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-30) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `configure-and-deploy-server` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-30). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/apihub/locations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
