---
source: https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/mcp-server
---

# CX Agent Studio remote MCP server

Preview. CX Agent Studio provides a remote Model Context Protocol (MCP) server that agents and AI applications (for example the Gemini CLI or Antigravity) can use to edit CX Agent Studio resources. It is enabled when you enable the Customer Experience Agent Studio API.

## Signature / Usage

### Configure an MCP client

Enter the following in the AI application that connects to the remote MCP server:

- **Server name**: CES MCP server
- **Server URL** or **Endpoint**: `https://ces.googleapis.com/mcp`
- **Transport**: Streamable HTTP
- **Authentication details**: your Google Cloud credentials, your OAuth Client ID and secret, or an agent identity and credentials.
- **OAuth scope**: the OAuth 2.0 scope you want to use; the CX Agent Studio MCP tool scope is `https://www.googleapis.com/auth/ces`.

### List tools

Use the MCP inspector or send a `tools/list` HTTP request directly. The `tools/list` method doesn't require authentication.

Adapted (not in the official docs): `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero, the URL is in double quotes, so the endpoint you substitute stays one argument, and the `Accept` header lists `text/event-stream` next to `application/json`: the MCP 2026-07-28 Streamable HTTP transport (https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http) says "The client **MUST** include an `Accept` header listing both `application/json` and `text/event-stream` as supported content types." The server may then answer with `Content-Type: text/event-stream` (an SSE response stream) instead of a single JSON object; with `-N` (`--no-buffer`; `man curl`: "Disables the buffering of the output stream."), curl prints either as it arrives. `-q` is the first argument, so curl does not read a `.curlrc` that could add a default authentication header to this unauthenticated request.

```bash
curl -q -N --fail-with-body -X POST "https://ces.googleapis.com/TOOLSET_ENDPOINT" \
    -H 'Content-Type: application/json' \
    -H 'Accept: application/json, text/event-stream' \
    -H 'MCP-Protocol-Version: MCP_PROTOCOL_VERSION' \
    -H 'Mcp-Method: tools/list' \
    -d '{
      "jsonrpc": "2.0",
      "id": 1,
      "method": "tools/list",
      "params": {
        "_meta": {
          "io.modelcontextprotocol/protocolVersion": "MCP_PROTOCOL_VERSION",
          "io.modelcontextprotocol/clientCapabilities": {
            "extensions": {
              "io.modelcontextprotocol/ui": {
                "mimeTypes": ["text/html;profile=mcp-app"]
              }
            }
          }
        }
      }
    }'
```

### Model Armor: set the API endpoint

The source sets the Model Armor endpoint with `gcloud config set api_endpoint_overrides/modelarmor "https://modelarmor.LOCATION.rep.googleapis.com/"`. Not in the official docs: that writes the override to your active gcloud configuration, so it stays for later Model Armor commands and replaces an override you had set. The Model Armor commands below instead set it only for that command with the environment variable `CLOUDSDK_API_ENDPOINT_OVERRIDES_MODELARMOR`. `gcloud topic startup` says "each gcloud property has a corresponding environment variable. They take the form: CLOUDSDK_SECTION_PROPERTY."; with gcloud 593.0.0 and an empty configuration directory, `gcloud config get api_endpoint_overrides/modelarmor` printed the URL from that variable and `(unset)` without it, and the configuration file was not changed.

### Model Armor: protect MCP tool calls and responses with a floor setting

Not in the official docs: the command below changes project-wide floor-setting fields, not only the MCP-specific ones (`--enable-floor-setting-enforcement=TRUE`, the malicious URI filter and the RAI filters apply to every integration that uses the same floor setting), and it keeps the existing logging setting, so payload logging may already be on. Before you run it, check which integrations rely on this floor setting, and check the project's current floor setting with `CLOUDSDK_API_ENDPOINT_OVERRIDES_MODELARMOR="https://modelarmor.LOCATION.rep.googleapis.com/" gcloud model-armor floorsettings describe --full-uri='projects/PROJECT_ID/locations/global/floorSetting'` (the same endpoint override as the commands below) (gcloud 593.0.0: "Displays the floor setting resource with the given name.") to review its existing rules (its filters and enforcement), and look at `googleMcpServerFloorSetting.enableCloudLogging` ("If true, log Model Armor filter results to Cloud Logging."); if it is `true`, review what will be logged and who can read those logs first. In the same output, look at `googleMcpServerFloorSetting.apis`: the command below does not change it, and the gcloud 593.0.0 `modelarmor` v1 client messages describe it as "List of MCP servers for which the MCP floor setting is applicable. Examples: "bigquery.googleapis.com/mcp", "run.googleapis.com/mcp" Empty list denotes that the floor setting is applicable to all MCP servers." Rely on this step for the CX Agent Studio MCP server only if the list is empty or includes that server (in the examples' form, `ces.googleapis.com/mcp`; the official docs do not name the entry for this list); otherwise do not rely on it.

Adapted (not in the official docs): the source's command also passes `--enable-google-mcp-server-cloud-logging`; it is left out here, so this step turns on inspection and blocking and does not change the logging setting. The command is prefixed with `CLOUDSDK_API_ENDPOINT_OVERRIDES_MODELARMOR` (see the endpoint step above) instead of relying on `gcloud config set`. Turning logging on and off are the separate steps below. The GA help does not say what happens to a field whose flag is left out; in gcloud 593.0.0 (`surface/model_armor/floorsettings/update.py`), `google_mcp_server_floor_setting.enable_cloud_logging` is added to the update mask only when `--[no-]enable-google-mcp-server-cloud-logging` is given, and `--add-integrated-services` without that flag adds only the enforcement fields.

```bash
CLOUDSDK_API_ENDPOINT_OVERRIDES_MODELARMOR="https://modelarmor.LOCATION.rep.googleapis.com/" \
gcloud model-armor floorsettings update \
--full-uri='projects/PROJECT_ID/locations/global/floorSetting' \
--enable-floor-setting-enforcement=TRUE \
--add-integrated-services=GOOGLE_MCP_SERVER \
--google-mcp-server-enforcement-type=INSPECT_AND_BLOCK \
--malicious-uri-filter-settings-enforcement=ENABLED \
--add-rai-settings-filters='[{"confidenceLevel": "MEDIUM_AND_ABOVE", "filterType": "DANGEROUS"}]'
```

### Model Armor: log MCP sanitization results (opt-in)

Not in the official docs: turn on Cloud Logging only after you have reviewed what is stored and who can read it; with logging enabled, Model Armor logs the entire payload (see Notes).

Adapted (not in the official docs): the `--enable-google-mcp-server-cloud-logging` flag of the source's command, run as its own update. In gcloud 593.0.0 (`surface/model_armor/floorsettings/update.py`), this flag adds only `google_mcp_server_floor_setting.enable_cloud_logging` to the update mask, so the other floor-setting fields are not changed. The command is prefixed with `CLOUDSDK_API_ENDPOINT_OVERRIDES_MODELARMOR` (see the endpoint step above) instead of relying on `gcloud config set`.

```bash
CLOUDSDK_API_ENDPOINT_OVERRIDES_MODELARMOR="https://modelarmor.LOCATION.rep.googleapis.com/" \
gcloud model-armor floorsettings update \
--full-uri='projects/PROJECT_ID/locations/global/floorSetting' \
--enable-google-mcp-server-cloud-logging
```

### Model Armor: stop logging MCP sanitization results

Adapted (not in the official docs): the disabling form of the same flag, run as its own update (GA `gcloud model-armor floorsettings update` help, gcloud 593.0.0: "Use --enable-google-mcp-server-cloud-logging to enable and --no-enable-google-mcp-server-cloud-logging to disable."). Like the enabling form, it adds only `google_mcp_server_floor_setting.enable_cloud_logging` to the update mask. The command is prefixed with `CLOUDSDK_API_ENDPOINT_OVERRIDES_MODELARMOR` (see the endpoint step above) instead of relying on `gcloud config set`.

```bash
CLOUDSDK_API_ENDPOINT_OVERRIDES_MODELARMOR="https://modelarmor.LOCATION.rep.googleapis.com/" \
gcloud model-armor floorsettings update \
--full-uri='projects/PROJECT_ID/locations/global/floorSetting' \
--no-enable-google-mcp-server-cloud-logging
```

### Model Armor: stop scanning MCP traffic

Not in the official docs: this command changes the project-wide floor setting; it turns off Model Armor inspection and blocking for every MCP use in the project that relies on this floor setting. Run it only if you intend to stop it for the whole project, after checking which integrations depend on it.

Adapted (not in the official docs): the command is prefixed with `CLOUDSDK_API_ENDPOINT_OVERRIDES_MODELARMOR` (see the endpoint step above) instead of relying on `gcloud config set`.

```bash
CLOUDSDK_API_ENDPOINT_OVERRIDES_MODELARMOR="https://modelarmor.LOCATION.rep.googleapis.com/" \
gcloud model-armor floorsettings update \
  --full-uri='projects/PROJECT_ID/locations/global/floorSetting' \
  --remove-integrated-services=GOOGLE_MCP_SERVER
```

## Notes

- Placeholders: `LOCATION` is the region where you use Model Armor, `PROJECT_ID` your project ID, `TOOLSET_ENDPOINT` the remainder of the MCP endpoint after the service name (for example `mcp/toolset-name`), `MCP_PROTOCOL_VERSION` the MCP protocol version (for example `2026-07-28`).
- Preview: subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms; Pre-GA features are available "as is" and might have limited support.
- Stateless core: with MCP version 2026-07-28 MCP changes from a bidirectional, stateful protocol to a stateless one. There is no `initialize`/`initialized` handshake or `Mcp-Session-Id`; each request carries all the information it needs in HTTP headers or the `_meta` parameter. Servers can request more information through multi-round-trip requests (MRTR). Required headers include those required by the MCP specification (protocol version header, standard request headers) and custom headers the server defines, mirrored from the tool's input schema using the `x-mcp-header` property.
- Required role on the project: MCP Tool User (`roles/mcp.toolUser`), which contains the permission `mcp.tools.call`.
- Web applications and some desktop applications must allowlist a redirect URI when creating the client ID and secret; custom redirect URIs aren't supported.
- IAM deny and allow policies can't control non-Google Cloud MCP servers.
- Authentication uses OAuth 2.0 with IAM; all Google Cloud identities are supported. Create a separate identity for agents that use MCP tools so access can be controlled and monitored.
- Workflows: use the remote MCP server for real-time changes through API calls (speed and prototyping), or use the server's `export_app` tool to download the agent, edit the files locally, and push changes back with `import_app` (scale and control).
- Example tools advertised by the server: `list_agents()`, `create_tool(name, python_code, ...)`, `update_instruction(agent_name, new_instruction)`, `run_evaluation(dataset)`. The full tool list is on the Customer Experience Agent Studio MCP reference page.
- Limitations: large agent configurations may exceed the context window of some coding models when retrieving full agent definitions; fetch specific sub-components (for example one tool) and restart the agent session periodically. Direct mutation (API calls) is generally faster for small changes; for massive refactors use the Export, Local Edit, Import workflow.
- The MCP server can change and delete CX Agent Studio resources (for example agents, tools and instructions) on behalf of the connected AI application. Use a dedicated identity, and try it in a disposable project first.
- Adapted from the official docs: the source enables MCP inspection and Cloud Logging in one `gcloud model-armor floorsettings update` command (`--enable-google-mcp-server-cloud-logging`); the page enables inspection and blocking without any logging flag (the existing logging setting is not changed), and turns logging on and off in separate updates with `--enable-google-mcp-server-cloud-logging` and `--no-enable-google-mcp-server-cloud-logging`.
- Adapted from the official docs: the source sets the endpoint with `gcloud config set api_endpoint_overrides/modelarmor ...`, which persists in the active configuration; the page passes it per command as `CLOUDSDK_API_ENDPOINT_OVERRIDES_MODELARMOR=...` (`gcloud topic startup`: "CLOUDSDK_SECTION_PROPERTY"), checked with gcloud 593.0.0 `gcloud config get`.
- Model Armor: when Model Armor is enabled with logging enabled, it logs the entire payload, which might expose sensitive information in your logs. Model Armor is available in certain regions; using an MCP server in a jurisdiction Model Armor doesn't support can change routing and might break data residency compliance for in-use and in-transit data.
- Don't enable the prompt injection and jailbreak filter unless your MCP traffic carries natural language data. If the agent and the MCP server are in different projects you can create floor settings in both projects; Model Armor is then invoked twice.
- Floor settings and general Model Armor configuration can affect more than MCP: because Model Armor integrates with services like Vertex AI, any change to floor settings can affect traffic scanning and safety behaviors across all integrated services. Floor setting changes apply to the whole project.
- `gcloud model-armor floorsettings update` flags used above exist in GA gcloud 593.0.0 (`--google-mcp-server-enforcement-type` defaults to `INSPECT_ONLY`); Model Armor itself is covered by the gcp-security-compliance skill.
- Enabling the Model Armor API requires `serviceusage.services.enable` (Service Usage Admin, `roles/serviceusage.serviceUsageAdmin`, or Owner). The source also shows Console and Cloud Shell steps, and IAM allow/deny policies that can restrict MCP use by principal, tool properties such as the read-only attribute, service or tool name, and OAuth client ID.
- Distinct from MCP tools (on `open-api.md`): this page is the server coding assistants use to edit CX Agent Studio resources; MCP tools are how an agent calls an external MCP server. It is also not an Anthropic or OpenAI MCP host configuration.
- Adapted from the official docs: `--fail-with-body` (curl 7.76.0 or later) is added so that an HTTP 4xx/5xx response exits non-zero, and `-N` (`--no-buffer`) so that SSE events are shown as they arrive. The source's unquoted URL `https://ces.googleapis.com/TOOLSET_ENDPOINT` is double-quoted. The source's `-H 'Accept: application/json'` becomes `-H 'Accept: application/json, text/event-stream'`, as the MCP 2026-07-28 Streamable HTTP transport requires for every POST; the spec also says the server "**MUST** return either `Content-Type: application/json` (a single JSON object) or `Content-Type: text/event-stream` (an SSE response stream)".
- Not in the official docs: the logging field is `googleMcpServerFloorSetting.enableCloudLogging` (gcloud 593.0.0 `modelarmor` v1 client messages: "Optional. If true, log Model Armor filter results to Cloud Logging."); `gcloud model-armor floorsettings describe` "Displays the floor setting resource with the given name."
- Adapted from the official docs: `-q` is added as the first curl argument of the `tools/list` example (`man curl`, curl 8.7.1: "-q, --disable: If used as the first parameter on the command line, the curlrc config file is not read or used."), as in the A2A curl examples of this category. Checked with curl 8.7.1 against a listener on 127.0.0.1 and a test `HOME` whose `.curlrc` sets `header = "Authorization: Bearer ..."`: without `-q` the `Authorization` header was sent, with `-q` it was not.
- Not in the official docs: the public `modelarmor` v1 Discovery document (https://modelarmor.googleapis.com/$discovery/rest?version=v1, revision 20261111) does not list `apis` on `McpServerFloorSetting`; the field and its description come from the gcloud 593.0.0 `modelarmor` v1 client messages, and the `gcloud model-armor floorsettings update` help says of `--clear-google-mcp-server-apis`: "Empty list indicates that the floor setting is applicable to all Google MCP servers."
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/model-armor/floorsettings/describe (checked against the gcloud 593.0.0 help; retrieved 2026-11-22 JST)
- Source: https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http (Sending Messages to the Server; retrieved 2026-11-22 JST)
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/topic/startup (property environment variables; checked against the gcloud 593.0.0 help; retrieved 2026-11-22 JST)
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/mcp-server (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [open-api.md](./open-api.md)
- [tool.md](./tool.md)
