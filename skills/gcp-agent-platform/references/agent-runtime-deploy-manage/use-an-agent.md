---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-agent
---

# Use an Agent on Agent Runtime

How to query agents: through the Agent Platform SDK (same code locally or deployed), through the agent's underlying API on `localhost` or on the deployed `reasoningEngines` endpoint, or in the Google Cloud console Playground (ADK agents).

## Signature / Usage

### Call a deployed ADK API server through the underlying API

For an ADK API server deployed from a Dockerfile or container image, invoke `/api/run` (single response). Both run requests need an existing session (not in the official docs: the source passes a fixed `"s_abc"` that it never creates). First create one with the ADK API server route `POST /apps/{app_name}/users/{user_id}/sessions`, with the same `appName` and `userId` as the run requests; the `/api/` prefix on this route follows the source's `.../api/API_PATH` pattern, and the source does not show it for sessions (Notes). The response is the new session as JSON, and its `id` field holds the session ID (google-adk 2.15.0 returns `Session` with camelCase aliases: `id`, `appName`, `userId`). Use that value as `SESSION_ID` in both run requests. These calls assume that the ADK API server keeps sessions in a store that all its instances share and that survives restarts, not the in-memory default; see the ADK API server paragraph on deploy-an-agent-containers.md (not in the official docs).

`APP_NAME` is the name under which the ADK API server registered your agent, and the three requests below must use the same value (not in the official docs; the source writes `my_sample_agent`). google-adk 2.15.0 `adk api_server` serves `GET /list-apps`, which returns the registered app names: the names of the agent directories in the agents directory, or the one agent's name when the server runs a single agent (Notes). Through Agent Runtime it is requested as `.../api/list-apps`, which follows the same `.../api/API_PATH` pattern and is not shown in the source:

Adapted (not in the official docs): this request is not in the source. It uses the same `--fail-with-body`, `TOKEN`, `-H @<(printf ...)`, `-q`, subshell and quoted-URL handling as the requests below.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
"https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID/api/list-apps" )
```

These calls are for single-user use (not in the official docs): the caller chooses `userId` in the session path and in the run request, and IAM permission to call the runtime does not prove that the caller is that user or owns the session. In an API that several users share, derive the user ID on the server side from the authenticated principal. When the server creates a session, it sets `userId` to that ID, so the new `sessionId` belongs to that user; before any operation on an existing `sessionId` (run, stream, get, delete or list its events), it checks that the session's `userId` is the caller's. Grant the permissions that call the runtime (such as `aiplatform.reasoningEngines.query`) and the `aiplatform.sessions.*` permissions only to that backend's service identity, not to end users, so that every call goes through the check; besides `roles/aiplatform.user`, `roles/aiplatform.viewer` and the basic `roles/viewer` also contain `aiplatform.reasoningEngines.query` (IAM roles-permissions page for `aiplatform`).

These REST requests send the access token of the gcloud CLI's active account (`gcloud auth print-access-token` without `ACCOUNT`: "If not specified, the current active account will be used."), not the Application Default Credentials (ADC) that the SDK examples use. Run `gcloud auth login` and check the active account with `gcloud auth list` ("shows which account is active"), or use `gcloud auth application-default print-access-token` ("print an access token for your current Application Default Credentials") in its place to send the ADC token (gcloud 593.0.0 help).

Adapted (not in the official docs): this session-creation request is not in the source. It sends `-d '{}'`, an empty `CreateSessionRequest`, so the server generates "a random session ID", and it uses the same `--fail-with-body`, `TOKEN`, `-H @<(printf ...)`, `-q` and subshell handling as the run requests below. The URL is in double quotes, so a value that replaces a placeholder is not split at spaces or expanded as a file name pattern by the shell. The app name is `APP_NAME`, as in the run requests.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
-H "Content-Type: application/json" \
"https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID/api/apps/APP_NAME/users/u_123/sessions" -d '{}' )
```

Then call `/api/run` with the returned `id` as `SESSION_ID`:

Adapted (not in the official docs): `"sessionId": "s_abc"` is replaced with `"SESSION_ID"`, the `id` returned by the session-creation request. Added `--fail-with-body`, so an HTTP error makes `curl` exit non-zero instead of looking like success. The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; `-q` comes first so that curl does not read `.curlrc`, and the command runs in a subshell that starts with `set +x` and `set +a`, so shell tracing does not print the token, it is not exported to `curl`, and `TOKEN` does not stay in your shell. The URL, unquoted in the source, is in double quotes, so a value that replaces a placeholder is not split at spaces or expanded as a file name pattern by the shell. `"appName": "my_sample_agent"` is replaced with `"APP_NAME"`, the registered app name.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
-H "Content-Type: application/json" \
"https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID/api/run" -d '{
  "appName": "APP_NAME",
  "userId": "u_123",
  "sessionId": "SESSION_ID",
  "newMessage": {
    "role": "user",
    "parts": [{"text": "What is the capital of France?"}]
  }
}' )
```

and `/api/run_sse` (streaming), which takes the same caller-chosen `userId` and `sessionId`; the same single-user limit and the same server-side checks apply:

Adapted (not in the official docs): `"sessionId": "s_abc"` is replaced with `"SESSION_ID"`, the same session ID as for `/api/run`. Added `--fail-with-body`, so an HTTP error makes `curl` exit non-zero instead of looking like success, and `--no-buffer`, so the server-sent events are printed as they arrive. The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; `-q` comes first so that curl does not read `.curlrc`, and the command runs in a subshell that starts with `set +x` and `set +a`, so shell tracing does not print the token, it is not exported to `curl`, and `TOKEN` does not stay in your shell. The URL, unquoted in the source, is in double quotes, so a value that replaces a placeholder is not split at spaces or expanded as a file name pattern by the shell. `"appName": "my_sample_agent"` is replaced with `"APP_NAME"`, the registered app name.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body --no-buffer \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
-H "Content-Type: application/json" \
"https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID/api/run_sse" -d '{
  "appName": "APP_NAME",
  "userId": "u_123",
  "sessionId": "SESSION_ID",
  "newMessage": {
    "role": "user",
    "parts": [{"text": "What is the weather in New York?"}]
  },
  "streaming": true
}' )
```

## Options / Props

### Framework-specific usage guides

| Framework | Description |
|---|---|
| [Agent Development Kit (ADK)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-adk-agent) | Designed based on Google's internal best practices for developers building AI applications or teams needing to rapidly prototype and deploy robust agent-based solutions. |
| [Agent2Agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-a2a-agent) (preview) | The [Agent2Agent (A2A) protocol](https://a2a-protocol.org/) is an open standard designed to enable seamless communication and collaboration between AI agents. |
| [LangChain](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-a-langchain-agent) | Easier to use for basic use cases because of its predefined configurations and abstractions. |
| [LangGraph](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-a-langgraph-agent) | Graph-based approach to defining workflows, with advanced human-in-the-loop and rewind/replay capabilities. |
| [AG2 (formerly AutoGen)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-ag2-agent) | AG2 provides multi-agent conversation framework as a high-level abstraction for building LLM workflows. |
| [LlamaIndex](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-a-llamaindex-agent) (preview) | LlamaIndex's query pipeline offers a high-level interface for creating Retrieval-Augmented Generation (RAG) workflows. |
| [Custom](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-a-custom-agent) | Agents that were developed and deployed without the use of a framework-specific template. |
| [Runtime contract](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/runtime-contract) | HTTP API specification for custom container-based agents. |

### Playground support

| Framework | Chat with agent | View sessions |
|---|---|---|
| ADK | Supported | Supported. Requires agent to implement [Agent Platform Sessions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions) for persistency. |
| Agent2Agent (A2A) | Supported. Requires agent to implement [Agent Platform Sessions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions) for persistency. | Supported. Requires agent to use Agent Platform Sessions, and the agent must send the `user_id` value as part of the context object. For an example on how to pass the `user_id` value as part of the agent executor, see the [Get started with A2A](https://colab.sandbox.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/agents/agent_engine/tutorial_a2a_on_agent_engine.ipynb#scrollTo=R-d-VhZi7RIM) notebook. |

## Notes

- Endpoint patterns:
  - Agent served on localhost: `http://localhost:PORT_NUMBER/API_PATH` (`PORT_NUMBER` is the listening port, for example `8080`; `API_PATH` is the endpoint path such as ADK `run` or `run_sse`)
  - Deployed agent: `https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID/api/API_PATH` (the form of the source's `curl` examples above)
- With the Agent Platform SDK, query code is the same whether the agent runs locally or deployed; the supported operations vary by framework.
- The deployed endpoint is equivalent to replacing the localhost base URL with the deployed agent base URL. For custom containers, endpoints and request / response structures are defined by the runtime contract.
- Source inconsistency: the source's generic endpoint pattern is `https://LOCATION-aiplatform.googleapis.com/reasoningEngines/v1/projects/PROJECT_NUMBER/locations/LOCATION/reasoningEngines/RESOURCE_ID/api/API_PATH` (an extra `/reasoningEngines` before `/v1`, and `PROJECT_NUMBER` while its variable list names `PROJECT_ID`), but its own `curl` examples call `https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID/api/run`. The pattern above follows the `curl` examples, which use the same `v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID` prefix as the `reasoningEngines` methods of the `aiplatform.v1` Discovery document (the `/api/...` suffix itself is not in the Discovery document).
- Sessions: the source's examples pass a fixed `sessionId` (`s_abc`) and do not show creating it. In google-adk 2.15.0 (`google/adk/cli/api_server.py`, `_register_production_endpoints`), `POST /apps/{app_name}/users/{user_id}/sessions` creates a session (the request body is optional; `session_id` defaults to "a random session ID") and returns it, and `/run` and `/run_sse` answer 404 "Session not found" for an unknown `session_id` unless the server was started with `auto_create_session` (default `False` in `google/adk/cli/fast_api.py`). The `POST /apps/{app_name}/users/{user_id}/sessions/{session_id}` variant is marked deprecated ("Please use create_session instead"). The `/api/` prefix for this route follows the source's `.../api/API_PATH` pattern; the source does not show it for sessions. Adapted from the official docs: the page adds a session-creation request and uses its result as `SESSION_ID` in both run requests. The response is `_redacted_session_response(session)`, which returns `public_session(session).model_dump(exclude_none=True, by_alias=True, mode="json")`, and `Session` (`google/adk/sessions/session.py`) sets `alias_generator=alias_generators.to_camel`, so the ID is the JSON field `id`.
- `LOCATION` is the region where the agent is deployed (see the Agent Platform locations page).
- Playground (console): open Agent Platform Deployments, select the runtime, open the **Playground** tab, type a message, or click **New Session**. If OpenTelemetry traces are enabled you can view **Trace**, **Event** (graph of invoked APIs), **State** and **Sessions**.
- The source also shows the console steps in detail.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-agent (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body`.
- Adapted from the official docs: the `/api/run_sse` `curl` has no `--no-buffer` (`-N`, "Disable buffering of the output stream" in `curl --help all`); without it, curl buffers its output and the streamed events can appear late.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell.

- Adapted from the official docs: the source's `curl` URLs are unquoted; the examples put each URL in double quotes, so that replacing a placeholder such as `PROJECT_ID` with a shell variable (`"${PROJECT_ID}"`) does not lead to word splitting or pathname expansion of the URL.
- Adapted from the official docs: the source's run requests use `"appName": "my_sample_agent"`; the examples use the placeholder `APP_NAME` in the session path and in both run bodies. In google-adk 2.15.0 (`google/adk/cli/api_server.py`, `_register_production_endpoints`), `GET /list-apps` returns `self.agent_loader.list_agents()` (with `?detailed=true`, a `ListAppsResponse`), and `AgentLoader.list_agents` (`google/adk/cli/utils/agent_loader.py`) returns `[self._single_agent_name]` in single-agent mode and otherwise the sorted names of the subdirectories of the agents directory that look like agent directories.
## Related

- [deploy-an-agent.md](./deploy-an-agent.md)
- [manage-deployed-agents.md](./manage-deployed-agents.md)
- [runtime-contract.md](./runtime-contract.md)
