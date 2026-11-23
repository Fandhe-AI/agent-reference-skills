---
source: https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/tool/a2a-protocol
---

# A2A pass-through mode and streaming

Preview. An `Agent.RemoteA2aAgent` resource forwards each user message directly to a remote A2A agent and returns its response without an intermediate CX Agent Studio model call, which reduces turn latency and preserves the remote agent's exact wording. This page covers pass-through topologies, configuring a remote A2A agent over REST, returning control to a parent agent, and streaming responses. It belongs to the A2A Protocol tools page.

## Signature / Usage

### Create the Agent resource with `remoteA2aAgent`

`agent_type` is immutable on an existing `Agent` resource, so an `LlmAgent` can't be converted in place; create a `RemoteA2aAgent` resource and attach it as `rootAgent` or in `childAgents`.

Not in the official docs: set `protocolVersion` to match the `a2a-sdk` of the remote agent: `"0.3"` for `a2a-sdk` 0.3.x, such as the Cloud Run Dockerfile on [a2a-remote-agent-deployment.md](./a2a-remote-agent-deployment.md) (`a2a-sdk[all]==0.3.26`), and `"1.0"` for `a2a-sdk` 1.0 or later. The example below uses `"0.3"`.

Adapted (not in the official docs): `"protocolVersion": "1.0"` became `"0.3"`, to match the `a2a-sdk[all]==0.3.26` Dockerfile on the same source page. Also, the access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; the command runs in a subshell that starts with `set +x`, so a shell trace (`set -x`) does not print the token and `TOKEN` does not stay in your shell. `set +a; unset TOKEN;` comes next, so the new token is not exported to curl's environment even if the calling shell has `allexport` (`set -a`) on or has already exported `TOKEN`. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `-q` (the first argument) makes curl skip `.curlrc`, so a `trace` or `trace-ascii` set there cannot record the credential headers.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X POST \
  -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
  -H "X-Goog-User-Project: PROJECT_ID" \
  -H "Content-Type: application/json" \
  -d '{
    "displayName": "adk_chat_agent",
    "description": "Handles customer support chat conversations using ADK.",
    "remoteA2aAgent": {
      "a2aConfig": {
        "streamingEnabled": true,
        "apiAuthentication": {
          "serviceAgentIdTokenAuthConfig": {}
        },
        "inputVariableMapping": {
          "customer_tier": "session_customer_tier"
        },
        "outputVariableMapping": {
          "ticket_id": "session_ticket_id"
        },
        "agentCard": {
          "name": "adk_chat_agent",
          "description": "Customer support ADK chat agent.",
          "version": "1.0.0",
          "supportedInterfaces": [
            {
              "url": "REMOTE_AGENT_URL",
              "protocolBinding": "JSONRPC",
              "protocolVersion": "0.3"
            }
          ],
          "skills": [
            {
              "id": "customer_support",
              "name": "Customer Support",
              "description": "Answers account and billing questions.",
              "tags": ["support", "chat"]
            }
          ]
        }
      }
    }
  }' \
  "https://ces.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/apps/APP_ID/agents?agentId=adk_chat_agent" )
```

### Attach as `rootAgent` (full-session pass-through)

Not in the official docs: this PATCH changes the app's `rootAgent`, which the `ces` v1 Discovery document describes as "the entry point of the app"; new sessions of the whole app that do not set `SessionConfig.entryAgent` ("If not specified, the session will be handled by the root agent of the app.") go to the remote agent from then on. Run this PATCH only on a throwaway app. For an app in use, do not run it; set `SessionConfig.entryAgent` per session instead (see Notes). Routing a session with `SessionConfig.entryAgent` also skips `rootAgent`, and the `RemoteA2aAgent` node's own `guardrails` and model or tool `callbacks` are bypassed (Limitations in Notes), so before you route a production session this way, confirm that every check the app relies on is enforced on the remote agent or on the path the session actually takes; if it is not, do not switch.

Adapted (not in the official docs): The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; the command runs in a subshell that starts with `set +x`, so a shell trace (`set -x`) does not print the token and `TOKEN` does not stay in your shell. `set +a; unset TOKEN;` comes next, so the new token is not exported to curl's environment even if the calling shell has `allexport` (`set -a`) on or has already exported `TOKEN`. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `-q` (the first argument) makes curl skip `.curlrc`, so a `trace` or `trace-ascii` set there cannot record the credential headers.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X PATCH \
  -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
  -H "X-Goog-User-Project: PROJECT_ID" \
  -H "Content-Type: application/json" \
  -d '{
    "rootAgent": "projects/PROJECT_ID/locations/LOCATION/apps/APP_ID/agents/adk_chat_agent"
  }' \
  "https://ces.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/apps/APP_ID?updateMask=rootAgent" )
```

### Attach in `childAgents` (sub-agent pass-through)

Not in the official docs: the source sends a `childAgents` list with only the new agent. AIP-144 (Repeated fields) says of a repeated field: "A standard Update method has one key limitation: the user is only able to update the entire list. Field masks are unable to address individual entries in a repeated field. This means that the user must read the resource, make modifications to the repeated field value as needed, and send it back." and that race conditions "can be guarded against with ETags". The CX Agent Studio docs do not say that the `ces` API follows AIP-144; the `ces` v1 Discovery document has no add or remove method for agents (only `create`, `delete`, `get`, `list`, `patch`) and describes `Agent.etag` as "Etag used to ensure the object hasn't changed during a read-modify-write operation. If the etag is empty, the update will overwrite any concurrent changes." So read the parent agent, append the new reference to its current list, and send the whole list with the agent's `etag`. Try it on a disposable app first and read the parent agent again afterwards to check that `childAgents` lists every child agent exactly once. The command needs `jq` (checked with jq 1.7.1) and `mktemp`.

Adapted (not in the official docs): `jq -e` makes the build step fail when the GET returned an empty body (jq 1.7.1 manual, `--exit-status / -e`: "Sets the exit status of jq to 0 if the last output value was neither false nor null, 1 if the last output value was either false or null, or 4 if no valid result was ever produced"), and `[ -s ... ]` stops before the PATCH unless the body file is non-empty. Also, one subshell creates a private temporary directory (`umask 077`, `mktemp -d`) that a `trap` on `EXIT` removes when the subshell ends, also after a failure, so no file in the current directory is overwritten and the parent agent's configuration is not left behind. It reads the parent agent (`projects.locations.apps.agents.get`, `GET v1/{+name}`) into `${tmp}/parent-agent.json`, builds the PATCH body with `jq`, and sends it; each step runs only if the previous one succeeded (`&&`). The `jq` program stops with an error, so nothing is sent, if the parent agent has no `etag` or an empty one; otherwise it appends the new reference only if it is not already in the list and sends the whole list with that `etag`. The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; the command runs in a subshell that starts with `set +x`, so a shell trace (`set -x`) does not print the token and `TOKEN` does not stay in your shell. `set +a; unset TOKEN;` comes next, so the new token is not exported to curl's environment even if the calling shell has `allexport` (`set -a`) on or has already exported `TOKEN`. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `-q` (the first argument) makes curl skip `.curlrc`, so a `trace` or `trace-ascii` set there cannot record the credential headers.

```bash
( set +x; set +a; unset TOKEN; umask 077 && tmp=$(mktemp -d) && trap 'rm -rf -- "${tmp}"' EXIT &&
TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -sS \
  -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
  -H "X-Goog-User-Project: PROJECT_ID" \
  -o "${tmp}/parent-agent.json" \
  "https://ces.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/apps/APP_ID/agents/PARENT_AGENT_ID" &&
jq -e --arg new 'projects/PROJECT_ID/locations/LOCATION/apps/APP_ID/agents/adk_chat_agent' \
  '(.etag // "") as $e | if $e == "" then error("parent agent has no etag") else (.childAgents // []) as $c | {childAgents: (if any($c[]; . == $new) then $c else $c + [$new] end), etag: $e} end' \
  "${tmp}/parent-agent.json" > "${tmp}/child-agents.json" &&
[ -s "${tmp}/child-agents.json" ] &&
curl -q --fail-with-body -X PATCH \
  -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
  -H "X-Goog-User-Project: PROJECT_ID" \
  -H "Content-Type: application/json" \
  -d @"${tmp}/child-agents.json" \
  "https://ces.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/apps/APP_ID/agents/PARENT_AGENT_ID?updateMask=childAgents" )
```

### Return control to a parent agent

To return control to the parent agent within the same turn, emit a `Part` containing `gecx_a2a_agent_signal.handoff` in the remote agent's `Message` or `TaskStatus` update:

```json
{
  "data": {
    "gecx_a2a_agent_signal": {
      "handoff": {}
    }
  },
  "mediaType": "application/json"
}
```

Not in the official docs: the example above is the source's; the source does not say which A2A version it targets, and `mediaType` is not a field of `DataPart` in `a2a-sdk` 0.3.26. For a remote agent on `a2a-sdk` 0.3.x (`"protocolVersion": "0.3"`, as in the create example on this page), `a2a-sdk` 0.3.26 defines `DataPart` with `data`, `metadata` and `kind: Literal['data'] = 'data'` ("The type of this part, used as a discriminator. Always 'data'."), and `Part` as the union `TextPart | FilePart | DataPart`. Checked with Python 3, pydantic 2.13.4 and `a2a-sdk` 0.3.26's `a2a/types.py`: `Part.model_validate` accepts the 0.3 example below as a `DataPart`, and also accepts the source's example (it fills in `kind` and drops `mediaType`).

Adapted (not in the official docs): the 0.3 form of the same part, with `"kind": "data"` and without `mediaType`.

```json
{
  "kind": "data",
  "data": {
    "gecx_a2a_agent_signal": {
      "handoff": {}
    }
  }
}
```

### Receive streamed chunks with `streamRunSession`

Call `streamRunSession` with `?alt=sse`, and set `"enableTextStreaming": true` if native `LlmAgent` nodes share the session. Concatenate consecutive `outputs[].text` chunks until the final event with `"turnCompleted": true`. Not in the official docs: the `ces` v1 Discovery document defines no partial or final marker on `SessionOutput` (its fields are `audio`, `citations`, `diagnosticInfo`, `endSession`, `googleSearchSuggestions`, `image`, `payload`, `progress`, `text`, `toolCalls`, `turnCompleted`, `turnIndex`), only the rule for `enableTextStreaming`: "Clients should concatenate consecutive text outputs to render the complete response." Whether CX Agent Studio forwards a remote agent's final snapshot (as the `to_a2a()` sample below does) as a separate `outputs[].text` is not stated in the official docs, so concatenate only after you have checked with your agent that the last text does not repeat the streamed chunks; if it does, call unary `runSession` instead (the source: "Callers using unary `runSession` remain compatible and receive a buffered response."; see the Streaming line in [Notes](#notes)), and check its buffered response the same way, because the official docs do not say whether it avoids the repeated text.

Adapted (not in the official docs): removed `config.session`, which the `ces` REST request schema does not define (the URL path carries the session). Also, the access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; the command runs in a subshell that starts with `set +x`, so a shell trace (`set -x`) does not print the token and `TOKEN` does not stay in your shell. `set +a; unset TOKEN;` comes next, so the new token is not exported to curl's environment even if the calling shell has `allexport` (`set -a`) on or has already exported `TOKEN`. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `-q` (the first argument) makes curl skip `.curlrc`, so a `trace` or `trace-ascii` set there cannot record the credential headers.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -N -X POST \
  -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
  -H "X-Goog-User-Project: PROJECT_ID" \
  -H "Accept: text/event-stream" \
  -H "Content-Type: application/json" \
  -d '{
    "config": {
      "enableTextStreaming": true
    },
    "inputs": [
      {
        "text": "Explain my mobile plan upgrade options."
      }
    ]
  }' \
  "https://ces.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/apps/APP_ID/sessions/SESSION_ID:streamRunSession?alt=sse" )
```

Replace `SESSION_ID` with a unique conversation session identifier (the source's wording), along with `PROJECT_ID`, `LOCATION` and `APP_ID`. Not in the official docs, as on api-access.md in cx-agent-studio-deploy-evaluate-access: `SESSION_ID` identifies one conversation: generate a new ID when a new conversation starts, and reuse that ID only for further messages of the same conversation; never share one ID across conversations or users. That page generates it with `randomUUID()`, and the source's API access page (https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/deploy/api-access) requires an ID that matches the regular expression `[a-zA-Z0-9][a-zA-Z0-9-_]{4,62}`.

### Configure an ADK remote agent for token streaming (`to_a2a()`)

Enable `StreamingMode.SSE` on `RunConfig` and pass `force_new_version=True` to `A2aAgentExecutor` (the source's step also attaches an `after_event` `ExecuteInterceptor`; see Notes).

Not in the official docs: this example needs `google-adk` 2.15.0 (the version its names were checked against, see Notes) with `a2a-sdk` 0.3.26. `google-adk` 2.15.0's METADATA requires `a2a-sdk[http-server]>=0.3.4,<2` for the `a2a` extra and `Requires-Python: >=3.11`, so `"google-adk[a2a]==2.15.0" "a2a-sdk[all]==0.3.26"` meets those constraints; that the combination runs this example is not confirmed in the official docs. Deploy it to Cloud Run only. The Cloud Run steps on [a2a-remote-agent-deployment.md](./a2a-remote-agent-deployment.md) pin another version, so change it there: in the Cloud Run Dockerfile, replace `"google-adk[a2a]==1.32.0"` with `"google-adk[a2a]==2.15.0"` and start the app with uvicorn as that page shows. The example cannot be deployed with the Agent Runtime steps on that page: their deploy script imports `agent_runtime` from `app.agent_runtime_app` and calls `agent_runtime.register_operations()`, and this example only builds a Starlette `app` with `to_a2a()`; the official docs give no Agent Runtime entry point for it. `google-adk` 1.32.0 (PyPI wheel) has `force_new_version` and `after_event`, but its `to_a2a()` has no `agent_executor_factory` parameter, so this example does not run on it as written.

Not in the official docs: this sample keeps its sessions in memory in a single process. `to_a2a()` is called without `runner`, and the `google-adk` 2.15.0 docstring says: "runner: Optional pre-built Runner object. If not provided, a default runner will be created using in-memory services." The source says that "Each outbound request includes only the delta conversation history since `RemoteA2aAgent` last responded", so a later turn that reaches another or a restarted Cloud Run instance would not have the earlier conversation. Use this sample only for single-instance testing. Before you rely on it for multi-turn traffic on Cloud Run, configure a shared persistent session store; `google-adk` 2.15.0 has `DatabaseSessionService` and `VertexAiSessionService` in `google/adk/sessions/`, but the official docs for this page do not show how to build a `runner` with one and pass it to `to_a2a()`, so stop and check the ADK documentation first.

Not in the official docs: this sample forwards every event, including ADK's final non-partial `TaskArtifactUpdateEvent` after the `partial=True` chunks (see Notes); before you concatenate its `outputs[].text`, apply the check in [Receive streamed chunks with `streamRunSession`](#receive-streamed-chunks-with-streamrunsession).

Adapted (not in the official docs): `to_a2a()` gets `host="SERVICE_HOST"` and `port=443` instead of the source's `host="0.0.0.0"` and `port=8080`, because `google-adk` 2.15.0 builds the Agent Card URL from them (`rpc_url = f"{protocol}://{host}:{port}{prefix}/"`), so the source's values advertise `https://0.0.0.0:8080/`; `SERVICE_HOST` is the host name of the deployed Cloud Run service URL (for example `my-adk-agent-12345-uc.a.run.app`), and uvicorn still listens on `0.0.0.0:$PORT` as on `a2a-remote-agent-deployment.md`. Also, the source's `after_event` `ExecuteInterceptor` (`dedupe_final_snapshot`), which returns `None` for the first non-partial `TaskArtifactUpdateEvent` of an artifact after its `partial=True` chunks, is removed, so that event reaches the client with its text, `last_chunk` and `metadata`; with it go the `TaskArtifactUpdateEvent` and `ExecuteInterceptor` imports and the `execute_interceptors` registration.

```python
from google.adk.a2a.converters.request_converter import (
    convert_a2a_request_to_agent_run_request,
)
from google.adk.a2a.executor.a2a_agent_executor import A2aAgentExecutor
from google.adk.a2a.executor.config import A2aAgentExecutorConfig
from google.adk.a2a.utils.agent_to_a2a import to_a2a
from google.adk.agents import LlmAgent
from google.adk.agents.run_config import RunConfig, StreamingMode

def create_streaming_executor(runner):
  def request_converter(req, part_converter):
    run_req = convert_a2a_request_to_agent_run_request(req, part_converter)
    run_req.run_config = run_req.run_config or RunConfig()
    run_req.run_config.streaming_mode = StreamingMode.SSE
    return run_req

  return A2aAgentExecutor(
      runner=runner,
      force_new_version=True,
      config=A2aAgentExecutorConfig(
          request_converter=request_converter,
      ),
  )

app = to_a2a(
    LlmAgent(
        name="support_agent",
        model="gemini-2.5-flash",
        instruction="Help the user.",
    ),
    host="SERVICE_HOST",
    port=443,
    protocol="https",
    agent_executor_factory=create_streaming_executor,
)
```

Not in the official docs: the official docs do not say how to learn `SERVICE_HOST` before the first deploy, so deploy in this order: (1) deploy the service once, in a dedicated test project as on [a2a-remote-agent-deployment.md](./a2a-remote-agent-deployment.md); (2) take the service URL from the deploy output; (3) before you redeploy, replace the `"SERVICE_HOST"` string literal in the `to_a2a()` call of the Python code above with that URL's host name (without `https://` or a path); setting a shell or Cloud Run environment variable named `SERVICE_HOST` does not change it. Then deploy again to the same test service created in (1), which creates a new revision of it, so the Agent Card advertises that service's URL; (4) check access by fetching the Agent Card at `/.well-known/agent-card.json` on the service with your own account; if that is denied, have an administrator grant you `roles/run.invoker` on this service only and for a limited time (an IAM condition with an expiry, following your organization's process), and remove exactly that binding after the check, so that otherwise only the CX Agent Studio service agent can invoke the service (the deployment page grants the role to that service agent only); confirm that its `url` is `https://SERVICE_HOST:443` (`google-adk` 2.15.0 builds `rpc_url = f"{protocol}://{host}:{port}{prefix}/"` and writes it with `url.rstrip("/")`); (5) only then connect CX Agent Studio to the service.

## Options / Props

### Transport and endpoint mapping

| Protocol binding | Protocol version | `streamingEnabled: false` | `streamingEnabled: true` (SSE) |
|---|---|---|---|
| `HTTP+JSON` | `1.0` | `POST BASE_URL/message:send` | `POST BASE_URL/message:stream` |
| `HTTP+JSON` | `0.3` | `POST BASE_URL/v1/message:send` | `POST BASE_URL/v1/message:stream` |
| `JSONRPC` | `1.0` | `"method": "SendMessage"` | `"method": "SendStreamingMessage"` |
| `JSONRPC` | `0.3` | `"method": "message/send"` | `"method": "message/stream"` |
| `GRPC` | `1.0` or `0.3` | Unary `A2AService/SendMessage` | Falls back to unary `SendMessage` |

## Notes

- Corrected from the official docs: the source `streamRunSession` body sets `"session": "projects/PROJECT_ID/locations/LOCATION/apps/APP_ID/sessions/SESSION_ID"` inside `config`; it was removed because `SessionConfig` in the Discovery document (`ces.v1`, `ces.v1beta`) has no `session` field and the URL path carries the session (`v1/{+session}:streamRunSession`, request `RunSessionRequest`).
- Preview: subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms; Pre-GA features are available "as is" and might have limited support.
- Default behavior: an A2A Protocol tool (`RemoteAgentTool`) invokes a remote agent as an LLM function call; the primary agent keeps session control, sends a unary `SendMessage` request and uses its own model to summarize the result. Use `RemoteA2aAgent` when the remote chat agent (for example one built with the Agent Development Kit) manages its own conversation wording.
- Topologies: full-session pass-through (`rootAgent`): set the `RemoteA2aAgent` as the application's `rootAgent`, or specify it in `SessionConfig.entryAgent`, so all chat turns go to the remote agent from the first turn while CX Agent Studio handles channels, authentication, DLP redaction and conversation logging. Sub-agent transfer (`childAgents`): add it to a parent agent's `childAgents` list and transfer with `{@AGENT: ...}` instructions or a `PARENT_TO_CHILD` `transferRules` handoff rule; subsequent user turns route directly to the remote agent until it returns control.
- Placeholders: `PROJECT_ID`; `REMOTE_AGENT_URL` is the base HTTPS URL of the remote A2A agent (for example `https://my-adk-agent-12345-uc.a.run.app`); `LOCATION` is the multi-region hosting your agent application, such as `us` or `eu` (the `ces` v1 Discovery document lists regional endpoints `ces.us.rep.googleapis.com` and `ces.eu.rep.googleapis.com`); `APP_ID`; `PARENT_AGENT_ID`; `SESSION_ID` is a unique conversation session identifier.
- After creating the resource the node appears in the CX Agent Studio console graph, where you can edit its agent card, `contextId` and authentication with **Modify agent card**. Configure `rootAgent`, `streamingEnabled` and variable mappings using the REST API or application export and import.
- Return control: `CHILD_TO_PARENT` handoff rules on native `LlmAgent` nodes aren't evaluated during `RemoteA2aAgent` turns. CX Agent Studio strips the signal part before returning text to the user and invokes the parent agent in the same turn. In ADK `A2aAgentExecutor` the `Part` can be attached to `final_event.status.message` inside an `ExecuteInterceptor` `after_agent` hook.
- Limitations: `RemoteA2aAgent` caches the remote agent's `contextId` across turns unless you override `a2aConfig.contextId` (for example `$context.variables.order_session_id`) or the remote agent sets `session_metadata.closed` to `true`; each outbound request carries only the delta conversation history in `message.metadata["gecx_a2a_agent_context"]`. Only `runSession` and `streamRunSession` are supported; bidirectional voice streaming with `BidiRunSession` isn't supported (use `RemoteAgentTool` for voice orchestrators). Provide an inline `agentCard` with `supportedInterfaces`; `agentRegistry` resolution on `RemoteA2aConfig` isn't supported (the Discovery document does define an `agentRegistry` field, which this page says is unsupported). Agent-level `instruction`, `modelSettings`, `tools`, `guardrails` and model or tool `callbacks` on the `RemoteA2aAgent` node are bypassed.
- Streaming: `"streamingEnabled": true` on `RemoteA2aConfig` opens a Server-Sent Events (SSE) stream to the remote A2A agent and forwards incremental chunks. Outbound streaming is supported only on `Agent.RemoteA2aAgent` (Preview); `RemoteAgentTool` executes unary `SendMessage` calls. Specify only the base HTTPS URL in `agentCard.supportedInterfaces[].url` and don't append `/message:stream`. Callers using unary `runSession` remain compatible and receive a buffered response.
- ADK `to_a2a()`: set `"protocolBinding": "JSONRPC"` in the CX Agent Studio `AgentCard` because `to_a2a()` mounts JSON-RPC routes by default; `"protocolVersion": "1.0"` with `a2a-sdk` 1.0 or later, `"0.3"` for `a2a-sdk` 0.3.x; `"HTTP+JSON"` if mounting REST routes, and set `capabilities.streaming=True` if providing a custom `AgentCard`. Not in the official docs: that `AgentCard` is the one the remote agent serves (for example the `agent_card` argument of `to_a2a()`); in `a2a-sdk` 0.3.26 it has `capabilities: AgentCapabilities` with `streaming` ("Indicates if the agent supports Server-Sent Events (SSE) for streaming responses."). It is not the `agentCard` in the create example on this page: in the `ces` v1 and v1beta Discovery documents, `RemoteA2aConfig.agentCard` is an `AgentCard` with only `name`, `description`, `version`, `supportedInterfaces` and `skills`, and no `capabilities` field, so `capabilities` is not added there.
- Adapted from the official docs: the source's `to_a2a(..., host="0.0.0.0", port=8080, protocol="https", ...)` would advertise `https://0.0.0.0:8080/` in the generated Agent Card; the page passes `host="SERVICE_HOST"` (the host of the deployed Cloud Run service URL) and `port=443`.
- Not in the official docs: in the `to_a2a()` sample, `host`, `port` and `protocol` set the URL written into the generated Agent Card (`google-adk` 2.15.0 docstring: "host: The host for the A2A RPC URL", "protocol: The protocol for the A2A RPC URL"); `to_a2a()` only builds a Starlette app and starts no listener. On Cloud Run, the uvicorn command in the deploy step on `a2a-remote-agent-deployment.md` starts a plain HTTP listener in the container, and Cloud Run serves the external HTTPS (container contract: "TLS is terminated by Cloud Run for HTTPS and gRPC, and then requests are proxied as HTTP/1 or gRPC to the container without TLS."). Keep Cloud Run authentication enabled and grant invoker access only to the CX Agent Studio service agent.
- Source: https://docs.cloud.google.com/run/docs/container-contract ("Transport layer encryption (TLS)"; retrieved 2026-11-22 JST; CC BY 4.0, code samples Apache 2.0)
- The ADK names in the Python sample exist in `google-adk` 2.15.0: `convert_a2a_request_to_agent_run_request` (`google/adk/a2a/converters/request_converter.py`), `A2aAgentExecutor` with `force_new_version` (`google/adk/a2a/executor/a2a_agent_executor.py`), `A2aAgentExecutorConfig` with `request_converter` (`google/adk/a2a/executor/config.py`; `execute_interceptors` defaults to `None`), and `to_a2a(..., host, protocol, agent_executor_factory)` (`google/adk/a2a/utils/agent_to_a2a.py`).
- Corrected from the official docs: the source's create example sets `"protocolVersion": "1.0"`, while its Cloud Run Dockerfile pins `a2a-sdk[all]==0.3.26` and its `to_a2a()` steps say "Set `"protocolVersion": "1.0"` when using `a2a-sdk` version 1.0 or later, or `"0.3"` for `a2a-sdk` 0.3.x"; the page uses `"0.3"` to match that Dockerfile.
- Adapted from the official docs: the source's `childAgents` example PATCHes a list with only the new agent with `updateMask=childAgents`. AIP-144 says a standard Update method can "only ... update the entire list" of a repeated field, so the user "must read the resource, make modifications to the repeated field value as needed, and send it back"; whether the `ces` API follows AIP-144 is not stated in the CX Agent Studio docs. The page reads the parent agent (`projects.locations.apps.agents.get`), builds the full list with `jq`, requires a non-empty `etag` (Discovery `Agent.etag`), and PATCHes only if the read and the `jq` step succeeded. Field names and paths are from the `ces` v1 Discovery document (`Agent.childAgents`, `Agent.etag`, `projects.locations.apps.agents.get` / `patch`). Checked with jq 1.7.1 and stub `gcloud` / `curl` commands in bash: a parent with an `etag` produced the full list and a PATCH; a parent without an `etag`, or with `"etag": ""`, made `jq` exit non-zero and no PATCH was sent; a failed GET sent no PATCH. With an existing `parent-agent.json` and `child-agents.json` in the current directory, both files were unchanged after a successful run and after a failed one, and the temporary directory was removed in both cases (bash 3.2 and zsh 5.9).
- Source: https://google.aip.dev/144 (Repeated fields, Update strategies; retrieved 2026-11-22 JST)
- Source: https://google.aip.dev/161 (repeated fields in field masks; retrieved 2026-11-22 JST)
- Adapted from the official docs: the source attaches `ExecuteInterceptor(after_event=dedupe_final_snapshot)`, whose code drops the final event (`if adk_event.partial: streamed_ids.add(aid)` / `elif aid in streamed_ids: streamed_ids.discard(aid)` / `return None`) without comparing its content. In `a2a-sdk` 0.3.26, `TaskArtifactUpdateEvent` carries the artifact, `last_chunk` ("If true, this is the final chunk of the artifact.") and `metadata` ("Optional metadata for extensions."), so dropping it can lose text that the partial chunks did not contain and the end-of-artifact signal. The page removes the interceptor and forwards the event as is. Trade-off: the client can receive the final aggregated snapshot after the partial chunks, which the source's step says the interceptor is for ("attach an `after_event` `ExecuteInterceptor` to drop ADK's final non-partial aggregated `TaskArtifactUpdateEvent` snapshot after `partial=True` token chunks have streamed, preventing duplicate text at the end of a turn"); handle it with the A2A artifact update fields, `append` ("If true, the content of this artifact should be appended to a previously sent artifact with the same ID.") and `last_chunk`. How CX Agent Studio renders a final snapshot that repeats streamed text is not stated in the official docs. Checked with Python 3, pyflakes and stub `google.adk` modules: the executor gets no `execute_interceptors`, and two partial events followed by a final event with `last_chunk=True` all reach the event queue, the final one with `last_chunk` still `True`.
- Adapted from the official docs: the handoff signal example is kept as the source writes it, and a 0.3 form with `"kind": "data"` is added for `a2a-sdk` 0.3.x (`DataPart.kind` in `a2a-sdk` 0.3.26 `a2a/types.py`).
- Not in the official docs: the token-streaming example's dependencies are `google-adk[a2a]==2.15.0` with `a2a-sdk[all]==0.3.26` (from the 2.15.0 METADATA `Requires-Dist`); the Cloud Run pin on `a2a-remote-agent-deployment.md` (1.32.0) has to be replaced for it, because `google-adk` 1.32.0's `to_a2a()` has no `agent_executor_factory`. The example is for Cloud Run only: the Agent Runtime deploy script needs `agent_runtime` from `app.agent_runtime_app` and its `register_operations()`, which the example does not define.
- Source: https://pypi.org/project/a2a-sdk/0.3.26/ (`a2a/types.py` in the wheel; retrieved 2026-11-22 JST)
- Source: https://pypi.org/project/google-adk/2.15.0/ (METADATA `Requires-Dist`, `google/adk/a2a/utils/agent_to_a2a.py`, `google/adk/sessions/database_session_service.py`, `google/adk/sessions/vertex_ai_session_service.py`; retrieved 2026-11-22 JST)
- Source: https://pypi.org/project/google-adk/1.32.0/ (`google/adk/a2a/utils/agent_to_a2a.py`; retrieved 2026-11-22 JST)
- This is Google's ADK and CX Agent Studio; it is unrelated to Claude Code or the Claude Agent SDK.
- Adapted from the official docs: the gcloud logging settings are our addition, not from the official docs. Measured only on gcloud 593.0.0: with `log_http=false`, `gcloud auth print-access-token` and its `application-default` form wrote the token to the gcloud log file; with `CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true`, no log file was written.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). The subshell with `set +x` keeps the token out of `set -x` / `bash -x` traces. `set +a` turns off allexport (GNU bash 5.3 manual, `set -a`: "Each variable or function that is created or modified is given the export attribute and marked for export to the environment of subsequent commands."; zsh 5.9 `zshoptions`, `ALL_EXPORT (-a, ksh: -a)`: "All parameters subsequently defined are automatically exported."), and `unset TOKEN` (bash: "For each name, remove the corresponding variable or function.") drops a `TOKEN` inherited by the subshell together with its export attribute, so the token assigned next is not in curl's environment. `--fail-with-body` (curl 7.76.0 or later) is added so that an HTTP 4xx/5xx response exits non-zero. `-q` is placed first (`man curl` 8.7.1, `-q, --disable`: "If used as the first parameter on the command line, the curlrc config file is not read or used."), because a `trace` / `trace-ascii` in `.curlrc` ("Enables a full trace dump of all incoming and outgoing data") would write the `Authorization` header to a file.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/deploy/api-access (`SESSION_ID` regular expression; retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/tool/a2a-protocol (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://ces.googleapis.com/$discovery/rest?version=v1 (Discovery document `ces.v1`, revision 20261016)
- Source: https://ces.googleapis.com/$discovery/rest?version=v1beta (Discovery document `ces.v1beta`, revision 20261016)

## Related

- [a2a-protocol.md](./a2a-protocol.md)
- [a2a-remote-agent-deployment.md](./a2a-remote-agent-deployment.md)
