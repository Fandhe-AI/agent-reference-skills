---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/network-services/mcp-transcoders
---

# gcloud network-services mcp-transcoders

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha network-services mcp-transcoders create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`AGENT_GATEWAY_ID`, `SERVICE_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha network-services mcp-transcoders create - create an MCP
        Transcoder

SYNOPSIS
    gcloud alpha network-services mcp-transcoders create MCP_TRANSCODER
        --agent-gateway=AGENT_GATEWAY --endpoints=[ENDPOINTS,...]
        --mcp-server-url=MCP_SERVER_URL [--async] [--description=DESCRIPTION]
        [--etag=ETAG] [--labels=[LABELS,...]] [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a global MCP transcoder my-mcp-transcoder associated with agent
    gateway AGENT_GATEWAY_ID, run:

        $ gcloud alpha network-services mcp-transcoders create \
            my-mcp-transcoder --location=global \
            --agent-gateway=projects/PROJECT_ID/locations/global/agentGateways/AGENT_GATEWAY_ID \
            --mcp-server-url="https://api.example.com/v1/mcp" \
            --endpoints="//agentregistry.googleapis.com/projects/PROJECT_ID/locations/global/services/SERVICE_ID" \
            --project=PROJECT_ID
```

### gcloud alpha network-services mcp-transcoders delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`MCP_TRANSCODER_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha network-services mcp-transcoders delete - delete an MCP
        Transcoder

SYNOPSIS
    gcloud alpha network-services mcp-transcoders delete
        (MCP_TRANSCODER : --location=LOCATION) [--async] [--etag=ETAG]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete the global MCP transcoder MCP_TRANSCODER_ID, run:

        $ gcloud alpha network-services mcp-transcoders delete \
            MCP_TRANSCODER_ID --location=global \
            --project=PROJECT_ID
```

### gcloud alpha network-services mcp-transcoders describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`MCP_TRANSCODER_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha network-services mcp-transcoders describe - get details of an
        MCP Transcoder

SYNOPSIS
    gcloud alpha network-services mcp-transcoders describe
        (MCP_TRANSCODER : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe the global MCP transcoder MCP_TRANSCODER_ID, run:

        $ gcloud alpha network-services mcp-transcoders describe \
            MCP_TRANSCODER_ID --location=global \
            --project=PROJECT_ID
```

### gcloud alpha network-services mcp-transcoders list

```text
NAME
    gcloud alpha network-services mcp-transcoders list - list MCP Transcoders

SYNOPSIS
    gcloud alpha network-services mcp-transcoders list --location=LOCATION
        [--return-partial-success] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all global MCP transcoders, run:

        $ gcloud alpha network-services mcp-transcoders list \
            --location=global
```

### gcloud alpha network-services mcp-transcoders refresh

Adapted (not in the official docs): in this help text, the `refresh` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`MCP_TRANSCODER_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha network-services mcp-transcoders refresh - refresh an MCP
        Transcoder

SYNOPSIS
    gcloud alpha network-services mcp-transcoders refresh
        (MCP_TRANSCODER : --location=LOCATION) [--async] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To refresh the global MCP transcoder MCP_TRANSCODER_ID, run:

        $ gcloud alpha network-services mcp-transcoders refresh \
            MCP_TRANSCODER_ID --location=global \
            --project=PROJECT_ID
```

### gcloud alpha network-services mcp-transcoders update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`MCP_TRANSCODER_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha network-services mcp-transcoders update - update an MCP
        Transcoder

SYNOPSIS
    gcloud alpha network-services mcp-transcoders update MCP_TRANSCODER
        [--agent-gateway=AGENT_GATEWAY] [--async] [--description=DESCRIPTION]
        [--endpoints=[ENDPOINTS,...]] [--etag=ETAG] [--location=LOCATION]
        [--mcp-server-url=MCP_SERVER_URL]
        [--labels=[LABELS,...]
          | --update-labels=[UPDATE_LABELS,...] --clear-labels
          | --remove-labels=REMOVE_LABELS] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update the MCP server URL for the global MCP transcoder
    MCP_TRANSCODER_ID, run:

        $ gcloud alpha network-services mcp-transcoders update \
            MCP_TRANSCODER_ID --location=global \
            --mcp-server-url="https://new.api.example.com/v2/mcp" \
            --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha network-services mcp-transcoders create` | `MCP_TRANSCODER` | POSITIONAL ARGUMENTS | ID of the mcpTranscoder or fully qualified identifier for the mcpTranscoder. |
| `gcloud alpha network-services mcp-transcoders create` | `--agent-gateway=AGENT_GATEWAY` | REQUIRED FLAGS | ID of the agentGateway or fully qualified identifier for the agentGateway. |
| `gcloud alpha network-services mcp-transcoders create` | `--endpoints=[ENDPOINTS,...]` | REQUIRED FLAGS | A list of resource URIs of Service resources (from Agent Registry) that contain the OpenAPI specifications. |
| `gcloud alpha network-services mcp-transcoders create` | `--mcp-server-url=MCP_SERVER_URL` | REQUIRED FLAGS | Specifies the MCP server URL used for the MCP request calls. |
| `gcloud alpha network-services mcp-transcoders create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha network-services mcp-transcoders create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | An optional description of the McpTranscoder resource. |
| `gcloud alpha network-services mcp-transcoders create` | `--etag=ETAG` | OPTIONAL FLAGS | Etag of the resource. |
| `gcloud alpha network-services mcp-transcoders create` | `--labels=[LABELS,...]` | OPTIONAL FLAGS | Set of labels associated with the McpTranscoder resource. |
| `gcloud alpha network-services mcp-transcoders create` | `--location=LOCATION` | OPTIONAL FLAGS | For resources \[agent-gateway, mcp\_transcoder\], provides fallback value for resource location attribute. |
| `gcloud alpha network-services mcp-transcoders delete` | `MCP_TRANSCODER` | POSITIONAL ARGUMENTS | ID of the mcpTranscoder or fully qualified identifier for the mcpTranscoder. |
| `gcloud alpha network-services mcp-transcoders delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the mcpTranscoder resource. |
| `gcloud alpha network-services mcp-transcoders delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha network-services mcp-transcoders delete` | `--etag=ETAG` | FLAGS | The etag of the McpTranscoder to delete. |
| `gcloud alpha network-services mcp-transcoders describe` | `MCP_TRANSCODER` | POSITIONAL ARGUMENTS | ID of the mcpTranscoder or fully qualified identifier for the mcpTranscoder. |
| `gcloud alpha network-services mcp-transcoders describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the mcpTranscoder resource. |
| `gcloud alpha network-services mcp-transcoders list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud alpha network-services mcp-transcoders list` | `--return-partial-success` | FLAGS | If true, allow partial responses for multi-regional Aggregated List requests. |
| `gcloud alpha network-services mcp-transcoders list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha network-services mcp-transcoders list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha network-services mcp-transcoders list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha network-services mcp-transcoders list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha network-services mcp-transcoders list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha network-services mcp-transcoders refresh` | `MCP_TRANSCODER` | POSITIONAL ARGUMENTS | ID of the mcpTranscoder or fully qualified identifier for the mcpTranscoder. |
| `gcloud alpha network-services mcp-transcoders refresh` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the mcpTranscoder resource. |
| `gcloud alpha network-services mcp-transcoders refresh` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha network-services mcp-transcoders update` | `MCP_TRANSCODER` | POSITIONAL ARGUMENTS | ID of the mcpTranscoder or fully qualified identifier for the mcpTranscoder. |
| `gcloud alpha network-services mcp-transcoders update` | `--agent-gateway=AGENT_GATEWAY` | FLAGS | ID of the agentGateway or fully qualified identifier for the agentGateway. |
| `gcloud alpha network-services mcp-transcoders update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha network-services mcp-transcoders update` | `--description=DESCRIPTION` | FLAGS | An optional description of the McpTranscoder resource. |
| `gcloud alpha network-services mcp-transcoders update` | `--endpoints=[ENDPOINTS,...]` | FLAGS | A list of resource URIs of Service resources (from Agent Registry) that contain the OpenAPI specifications. |
| `gcloud alpha network-services mcp-transcoders update` | `--etag=ETAG` | FLAGS | Etag of the resource. |
| `gcloud alpha network-services mcp-transcoders update` | `--location=LOCATION` | FLAGS | For resources \[agent-gateway, mcp\_transcoder\], provides fallback value for resource location attribute. |
| `gcloud alpha network-services mcp-transcoders update` | `--mcp-server-url=MCP_SERVER_URL` | FLAGS | Specifies the MCP server URL used for the MCP request calls. |
| `gcloud alpha network-services mcp-transcoders update` | `--labels=[LABELS,...]` | FLAGS | Set labels to new value. |
| `gcloud alpha network-services mcp-transcoders update` | `--update-labels=[UPDATE_LABELS,...]` | FLAGS | Update labels value or add key value pair. |
| `gcloud alpha network-services mcp-transcoders update` | `--clear-labels` | FLAGS | Clear labels value and set to empty map. |
| `gcloud alpha network-services mcp-transcoders update` | `--remove-labels=REMOVE_LABELS` | FLAGS | Remove existing value from map labels. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `refresh` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`AGENT_GATEWAY_ID`, `MCP_TRANSCODER_ID`, `PROJECT_ID`, `SERVICE_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/network-services/mcp-transcoders (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
