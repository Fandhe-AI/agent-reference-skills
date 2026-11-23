---
source: https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/tool/a2a-protocol
---

# A2A Protocol tools

Preview (the tools overview lists A2A Protocol tools as Preview; pass-through mode and streaming are marked Preview on this page). The Agent-to-Agent (A2A) protocol is an open messaging standard for autonomous AI agents. In CX Agent Studio, A2A Protocol tools let your agent application delegate tasks to external remote agents, or let external applications and orchestrators invoke your CX Agent Studio agents through standardized messaging. This page covers concepts, authentication, configuring the tool, inbound messaging and context handling; pass-through mode, streaming and deployment are on the companion pages.

## Signature / Usage

### Inbound authentication

An external caller must pass a valid Google-issued OAuth 2.0 access token in the `Authorization` header. For testing, the source generates a temporary access token for your active account with `gcloud auth print-access-token`; for programmatic clients it uses Application Default Credentials (ADC) with `gcloud auth application-default print-access-token`. Not in the official docs: both commands print a valid bearer token to the terminal, so do not run them on their own; read the token into a variable in a subshell and pass it in the header, as the curl test request below does.

In production use a dedicated Google service account with the `roles/ces.client` (`Customer Engagement Suite Client`) role. Not in the official docs: the curl request below also sends `X-Goog-User-Project`, so the caller needs `serviceusage.services.use` on that quota project (for example through `roles/serviceusage.serviceUsageConsumer`); the system parameters page says of `X-Goog-User-Project`: "A caller-specified project for quota and billing purposes. The caller must have `serviceusage.services.use` permission on the project." For setting the ADC quota project, see quick-setup.md in cx-agent-studio-overview-build.

### Enable the API

Enable the Gemini Enterprise for Customer Experience API (`ces.googleapis.com`) on your project and grant the calling principal or service account `roles/ces.client`:

```bash
gcloud services enable ces.googleapis.com --project=PROJECT_ID
```

### Agent card example

The sample JSON defines an agent card for a remote weather agent. Not in the official docs: the card below, as the source writes it, is for an agent that speaks `HTTP+JSON` with `"protocolVersion": "1.0"`, such as the CX Agent Studio endpoint in its `url`; with it, requests go to `POST BASE_URL/message:send`. For the Cloud Run sample on [a2a-remote-agent-deployment.md](./a2a-remote-agent-deployment.md) (`a2a-sdk[all]==0.3.26`), the only server that page configures concretely is the `to_a2a()` app, which serves JSON-RPC, so the card that matches its steps uses `"protocolBinding": "JSONRPC"` with `"protocolVersion": "0.3"` (see the paragraph before the second card and Notes); the second card (`HTTP+JSON`) needs a server that implements the REST routes (`POST BASE_URL/v1/message:send`), which that page does not show. In the **URL** field of the tool enter the remote agent's base endpoint URL (for example `https://ces.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/apps/APP_ID` or your Cloud Run service URL) and don't append `/message:send`; CX Agent Studio appends it at runtime. Not in the official docs: that appended REST path applies to the `HTTP+JSON` binding; by the source's transport table, `JSONRPC` with `"protocolVersion": "0.3"` (the `to_a2a()` setup) sends `"method": "message/send"` instead (see [Transport and endpoint mapping](./a2a-pass-through.md#transport-and-endpoint-mapping)). Not in the official docs: enter only the base URL in the **URL** field; the actual request path or method depends on the A2A version and transport (for `HTTP+JSON` 1.0, `POST BASE_URL/message:send`; for `HTTP+JSON` 0.3, `POST BASE_URL/v1/message:send`; for `JSONRPC`, the method `"message/send"` for 0.3 or `"SendMessage"` for 1.0), as described below and in [Transport and endpoint mapping](./a2a-pass-through.md#transport-and-endpoint-mapping).

```json
{
  "name": "weather_agent",
  "description": "Agent capable of querying weather conditions and local time for given locations.",
  "version": "0.1.0",
  "supportedInterfaces": [
    {
      "url": "https://ces.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/apps/APP_ID",
      "protocolBinding": "HTTP+JSON",
      "protocolVersion": "1.0"
    }
  ],
  "skills": [
    {
      "id": "get_weather",
      "name": "get_weather",
      "description": "Retrieves weather conditions for a specified location.",
      "tags": [
        "weather",
        "forecast"
      ],
      "examples": [],
      "inputModes": [],
      "outputModes": []
    },
    {
      "id": "get_current_time",
      "name": "get_current_time",
      "description": "Retrieves current local time for a specified city or timezone.",
      "tags": [
        "time",
        "clock"
      ],
      "examples": [],
      "inputModes": [],
      "outputModes": []
    }
  ]
}
```

Not in the official docs: a card for an `a2a-sdk[all]==0.3.26` server that implements the REST routes; the `to_a2a()` app that [a2a-remote-agent-deployment.md](./a2a-remote-agent-deployment.md) configures serves JSON-RPC instead and needs the `JSONRPC` binding described below. With `"protocolVersion": "0.3"` and `HTTP+JSON`, requests go to `POST BASE_URL/v1/message:send` (`POST BASE_URL/v1/message:stream` with streaming), as in [Transport and endpoint mapping](./a2a-pass-through.md#transport-and-endpoint-mapping); if your server mounts JSON-RPC routes instead, such as the token-streaming example built with `to_a2a()`, which "mounts JSON-RPC routes by default" (source), use `"protocolBinding": "JSONRPC"` with `"protocolVersion": "0.3"` (see that table and the create example on `a2a-pass-through.md`). `REMOTE_AGENT_URL` is the Cloud Run service URL.

Adapted (not in the official docs): the source's card with `"url": "REMOTE_AGENT_URL"` (the Cloud Run service URL) instead of the CX Agent Studio endpoint, and `"protocolVersion": "0.3"` instead of `"1.0"`, to match `a2a-sdk[all]==0.3.26`. The source's `to_a2a()` steps say "Set `"protocolVersion": "1.0"` when using `a2a-sdk` version 1.0 or later, or `"0.3"` for `a2a-sdk` 0.3.x".

```json
{
  "name": "weather_agent",
  "description": "Agent capable of querying weather conditions and local time for given locations.",
  "version": "0.1.0",
  "supportedInterfaces": [
    {
      "url": "REMOTE_AGENT_URL",
      "protocolBinding": "HTTP+JSON",
      "protocolVersion": "0.3"
    }
  ],
  "skills": [
    {
      "id": "get_weather",
      "name": "get_weather",
      "description": "Retrieves weather conditions for a specified location.",
      "tags": [
        "weather",
        "forecast"
      ],
      "examples": [],
      "inputModes": [],
      "outputModes": []
    },
    {
      "id": "get_current_time",
      "name": "get_current_time",
      "description": "Retrieves current local time for a specified city or timezone.",
      "tags": [
        "time",
        "clock"
      ],
      "examples": [],
      "inputModes": [],
      "outputModes": []
    }
  ]
}
```

### Routing instructions

Instruct the primary agent when to delegate to the A2A tool:

```text
If the user asks for weather information or local time, use {@TOOL: weather_agent}.
Pass the city or location specified by the user.
If the tool returns an error, inform the user that weather details are temporarily unavailable.
```

### Inbound endpoint

Send HTTP POST requests to this endpoint (replace `PROJECT_ID`, `LOCATION`, `APP_ID`). Not in the official docs: for `LOCATION`, use the `locations/...` value from the target app's own resource name (`projects/PROJECT_ID/locations/LOCATION/apps/APP_ID`) as it is, here and in the agent card's `url` above; the source describes `LOCATION` both as a region such as `us-central1` and as a multi-region such as `us` or `eu` (see Notes), so do not choose it from either example:

```text
https://ces.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/apps/APP_ID/message:send
```

Adapted (not in the official docs): the official payload and curl example put the message text in a `content` array; the `ces` v1 Discovery document defines `LfA2aV1Message` with a required `parts` array of `LfA2aV1Part` objects (with `text`) and no `content` field, so `content` was changed to `parts`.

```json
{
  "message": {
    "messageId": "msg-MY_UNIQUE_MESSAGE_UUID",
    "role": "ROLE_USER",
    "parts": [
      {
        "text": "Hello! I would like help checking my account balance."
      }
    ],
    "metadata": {
      "gecx_a2a_agent_context": "MY_SERIALIZED_AGENT_CONTEXT_STRING"
    }
  }
}
```

Not in the official docs: the source says that for inbound requests the application "deserializes the `gecx_a2a_agent_context` metadata and writes the `AgentContext.variables` directly into the current session", so treat those values as untrusted caller input and let your agent use only an explicit allowlist of variable names from them. Never base identity verification or authorization decisions (such as a customer ID or a verification state) on them; use values your server has verified instead, because OAuth and `roles/ces.client` authorize the call to the API, not the correctness of its metadata.

Adapted (not in the official docs): same change in the curl test request, `content` replaced by `parts` as defined by `LfA2aV1Message` in the `ces` v1 Discovery document. Also, the access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; the command runs in a subshell that starts with `set +x`, so a shell trace (`set -x`) does not print the token and `TOKEN` does not stay in your shell. `set +a; unset TOKEN;` comes next, so the new token is not exported to curl's environment even if the calling shell has `allexport` (`set -a`) on or has already exported `TOKEN`. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `-q` (the first argument) makes curl skip `.curlrc`, so a `trace` or `trace-ascii` set there cannot record the credential headers. The message ID comes from `uuidgen`, which the command needs (the source uses it too); it is generated into `MSG_ID` before the request, and nothing is sent if `uuidgen` is missing, fails or prints nothing, instead of sending `"messageId": "msg-"`.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth application-default print-access-token) && [ -n "$TOKEN" ] &&
MSG_ID=$(uuidgen) && [ -n "$MSG_ID" ] &&
curl -q --fail-with-body -X POST \
  -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
  -H "X-Goog-User-Project: PROJECT_ID" \
  -H "Content-Type: application/json" \
  -d '{
    "message": {
      "messageId": "msg-'"$MSG_ID"'",
      "role": "ROLE_USER",
      "parts": [
        {
          "text": "Hello!"
        }
      ]
    }
  }' \
  "https://ces.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/apps/APP_ID/message:send" )
```

## Options / Props

### Authentication and access control

| Direction | Target destination | Authentication mechanism | Required IAM role | Description |
|---|---|---|---|---|
| **Inbound** (External to CX Agent Studio) | CX Agent Studio agent application | OAuth 2.0 access token | `roles/ces.client` | Required for external callers to invoke the CX Agent Studio inbound endpoint. |
| **Outbound** (CX Agent Studio to CX Agent Studio) | CX Agent Studio agent in another project | Service agent | `roles/ces.client` | Granted to the calling project's service agent on the target project. |
| **Outbound** (CX Agent Studio to Cloud Run) | Cloud Run service | Service agent ID token | `roles/run.invoker` | Granted to the calling project's service agent on the Cloud Run service. |
| **Outbound** (CX Agent Studio to Vertex AI) | Vertex AI Agent Engine | Service agent OAuth | `roles/aiplatform.user` | Granted to the calling project's service agent on the target project. |
| **Outbound** (CX Agent Studio to third-party) | External endpoint (such as ServiceNow or Salesforce) | API Key or OAuth | Managed using Secret Manager | Stored credentials injected during tool execution. |

### A2A Protocol tools compared to Agent as a tool

| Feature | Agent as a tool | A2A Protocol tool |
|---|---|---|
| **Scope** | Intra-application (agents within the same CX Agent Studio app). | Inter-application (external agents, remote services, or third-party platforms). |
| **Communication** | Direct in-memory / internal execution. | Network HTTP requests using the A2A messaging standard. |
| **Use cases** | Reusing internal sub-agents without handing off the session. | Calling custom ADK agents on Cloud Run, Vertex AI, or external APIs. |
| **Protocol** | Platform-internal tool execution. | Standardized A2A JSON payload over REST. (Not in the official docs: REST in the source; the transport follows the Agent Card's `protocolBinding`, `HTTP+JSON` or `JSONRPC`; see Notes.) |

## Notes

- Corrected from the official docs: the original payload and curl body used `"content": [ { "text": "..." } ]`, and the source adds the note "In CX Agent Studio, the message payload uses the `content` field to contain message text parts." The `ces` v1 and v1beta Discovery documents (revision 20261016) define this exact endpoint as `ces.projects.locations.apps.message.send` (`POST v1/{+tenant}/message:send`) with the request body `LfA2aV1SendMessageRequest`, whose `message` is an `LfA2aV1Message`: its fields are `contextId`, `extensions`, `messageId`, `metadata`, `parts` ("Required. Parts is the container of the message content."), `referenceTaskIds`, `role` (enum `ROLE_UNSPECIFIED`, `ROLE_USER`, `ROLE_AGENT`) and `taskId`; there is no `content` field. Both examples therefore use `parts`; `messageId`, `role` and `metadata` are unchanged.
- The outbound service agent identity is `service-PROJECT_NUMBER@gcp-sa-ces.iam.gserviceaccount.com` (replace `PROJECT_NUMBER` with your project number).
- Execution models: delegation (the primary agent keeps session control, invokes the remote agent as a tool and summarizes the result; it sends only the parameters and context needed) and pass-through (Preview, see the companion page).
- All inter-agent communication is text-based. Voice input is converted to text first; raw audio streams and embeddings are not transmitted. Remote agent to CX Agent Studio supports the text modality only; CX Agent Studio to remote agent is modality-agnostic for CX Agent Studio, but the remote agent only receives text.
- Billing: if both primary and remote sessions are in CX Agent Studio in the same project, you are billed for 1 session; across multiple projects or third-party systems you are billed for 2 sessions.
- Source inconsistency: the inbound endpoint example says `LOCATION` is "the region hosting your agent application (such as `us-central1`)", while the pass-through section of the same source page (see `a2a-pass-through.md`) says "The multi-region hosting your CX Agent Studio agent application, such as `us` or `eu`"; the source does not reconcile the two, and both are kept as written; the `ces` v1 Discovery document lists regional endpoints only for `us` (`https://ces.us.rep.googleapis.com/`) and `eu` (`https://ces.eu.rep.googleapis.com/`). The page therefore says to take `LOCATION` from the target app's resource name instead of from either example.
- `Vertex AI Agent Engine` is now named Agent Runtime on Gemini Enterprise Agent Platform; the role `roles/aiplatform.user` keeps the old prefix.
- Not in the official docs: the comparison table's "Standardized A2A JSON payload over REST." is the source's wording; the transport that CX Agent Studio uses for a remote agent follows the Agent Card's `protocolBinding`, as in "Agent card example" above: `HTTP+JSON` for a server that exposes the REST binding, and `JSONRPC` for the `to_a2a()` setup, which serves JSON-RPC.
- Context and state: context is passed under the `gecx_a2a_agent_context` key (the `AgentContext` message) in `message.metadata`, as in the inbound request example above.
- Source inconsistency: the source's prose says "Context is passed in the metadata of the `SendMessageRequest` using the `gecx_a2a_agent_context` key", while its inbound example puts `gecx_a2a_agent_context` in `message.metadata` and its pass-through section names `message.metadata["gecx_a2a_agent_context"]`; this page's inbound example uses `message.metadata`. Outbound mapping: `RemoteAgentTool.input_variable_mapping` computes the `AgentContext.variables` sent to the remote agent. Inbound mapping: `RemoteAgentTool.output_variable_mapping` updates the primary agent's variables when the remote agent responds. For inbound requests the application deserializes the metadata and writes `AgentContext.variables` into the current session, and writes updated variables back when responding.
- Session closure: outbound requests always set `AgentContext.session_metadata.closed` to `false`; if the remote agent's response sets it to `true`, the A2A connection is terminated. For inbound responses the CX Agent Studio app sets `closed` to `true` if the session has ended.
- Stateful mode: remote sessions with CXAS apps are always stateful (primary and remote CXAS sessions share the same session ID). Remote sessions with third-party systems are stateless by default (each message is a new context ID); enable `RemoteAgentTool.stateful_agent` to cache and reuse the first context ID returned, until the remote agent responds with `AgentContext.session_metadata.closed == true`, which resets the cache. In the Discovery document the corresponding REST field is `statefulAgent` on `RemoteAgentTool`.
- LLM tool execution: the tool description and skill definitions are given to the model as function declarations; when the model delegates, the runtime translates the function call into an A2A HTTP request to the configured endpoint and passes the remote response back to the model.
- Remote agents built with the ADK can return either a normalized Task wrapper object (with artifacts) or direct Message payloads.
- A2A here is Google's CX Agent Studio feature; it is unrelated to Claude Code subagents, the Claude Agent SDK, or the OpenAI Agents SDK.
- Third-party endpoints (such as ServiceNow or Salesforce): configure the tool as above, select the authentication method the endpoint requires (such as API key or OAuth), and store credentials with Secret Manager.
- Adapted from the official docs: the source shows `gcloud auth print-access-token` and `gcloud auth application-default print-access-token` as standalone commands, which print a valid bearer token to stdout (and so to terminal scrollback or logs); the page names them in prose only, and the curl test request reads the token into `TOKEN` in a subshell and passes it with `-H @<(printf ...)`.
- Adapted from the official docs: the gcloud logging settings are our addition, not from the official docs. Measured only on gcloud 593.0.0: with `log_http=false`, `gcloud auth print-access-token` and its `application-default` form wrote the token to the gcloud log file; with `CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true`, no log file was written.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth application-default print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). The subshell with `set +x` keeps the token out of `set -x` / `bash -x` traces. `set +a` turns off allexport (GNU bash 5.3 manual, `set -a`: "Each variable or function that is created or modified is given the export attribute and marked for export to the environment of subsequent commands."; zsh 5.9 `zshoptions`, `ALL_EXPORT (-a, ksh: -a)`: "All parameters subsequently defined are automatically exported."), and `unset TOKEN` (bash: "For each name, remove the corresponding variable or function.") drops a `TOKEN` inherited by the subshell together with its export attribute, so the token assigned next is not in curl's environment. `--fail-with-body` (curl 7.76.0 or later) is added so that an HTTP 4xx/5xx response exits non-zero. `-q` is placed first (`man curl` 8.7.1, `-q, --disable`: "If used as the first parameter on the command line, the curlrc config file is not read or used."), because a `trace` / `trace-ascii` in `.curlrc` ("Enables a full trace dump of all incoming and outgoing data") would write the `Authorization` header to a file.
- Adapted from the official docs: the source has one agent card (`HTTP+JSON`, `"protocolVersion": "1.0"`) and says its URL may be the CX Agent Studio endpoint or your Cloud Run service URL; the page keeps that card as written and adds a second card for the Cloud Run sample that pins `a2a-sdk[all]==0.3.26`, with `"protocolVersion": "0.3"`, whose `HTTP+JSON` requests go to `/v1/message:send` (see the transport and endpoint mapping table on `a2a-pass-through.md`).
- Adapted from the official docs: the source puts `$(uuidgen)` inside the curl body, so if `uuidgen` is missing or prints nothing, curl still runs and sends `"messageId": "msg-"`. The page generates the ID first (`MSG_ID=$(uuidgen) && [ -n "$MSG_ID" ] &&`) in the same subshell as the token. Checked with bash 3.2 and zsh 5.9 and stub `gcloud` / `uuidgen` / `curl` commands: with a working `uuidgen` the body carried `msg-` plus its output; with `uuidgen` missing, failing or printing nothing, curl was not called and the subshell exited non-zero; the calling shell kept running.
- Not in the official docs: with `google-adk` 2.15.0 and `a2a-sdk` 0.3.x, `to_a2a()` mounts `a2a-sdk`'s `A2AStarletteApplication` (docstring: "Handles incoming JSON-RPC requests, routes them to the appropriate handler methods, and manages response generation including Server-Sent Events (SSE).") with `add_routes_to_app(app)`, whose defaults are the JSON-RPC route `/` (`DEFAULT_RPC_URL = '/'`) and the agent card route `/.well-known/agent-card.json` (`AGENT_CARD_WELL_KNOWN_PATH`), so it serves its own agent card at that path. The card that ADK builds for it sets `"preferredTransport"` to JSON-RPC (`AgentCardBuilder.build()` passes `protocol_binding=_compat.TP_JSONRPC`, which `build_agent_card` writes as `"preferredTransport"` for `a2a-sdk` 0.3.x). The CX Agent Studio card is configured separately, so set its `protocolBinding` to `"JSONRPC"` for that server.
- Source: https://pypi.org/project/google-adk/2.15.0/ (`google/adk/a2a/utils/agent_to_a2a.py`, `google/adk/a2a/_compat.py`, `google/adk/a2a/utils/agent_card_builder.py`; retrieved 2026-11-22 JST)
- Source: https://pypi.org/project/a2a-sdk/0.3.26/ (`a2a/server/apps/jsonrpc/starlette_app.py`, `a2a/utils/constants.py` in the wheel; retrieved 2026-11-22 JST)
- Source: https://docs.cloud.google.com/apis/docs/system-parameters (`X-Goog-User-Project`, `serviceusage.services.use`; retrieved 2026-11-22 JST; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/tool/a2a-protocol (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://ces.googleapis.com/$discovery/rest?version=v1 (Discovery document `ces.v1`, revision 20261016)
- Source: https://ces.googleapis.com/$discovery/rest?version=v1beta (Discovery document `ces.v1beta`, revision 20261016)

## Related

- [a2a-pass-through.md](./a2a-pass-through.md)
- [a2a-remote-agent-deployment.md](./a2a-remote-agent-deployment.md)
- [agent-as-tool.md](./agent-as-tool.md)
- [tool.md](./tool.md)
