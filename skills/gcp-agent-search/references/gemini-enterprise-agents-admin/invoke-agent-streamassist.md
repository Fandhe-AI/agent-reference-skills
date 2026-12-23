---
source: https://docs.cloud.google.com/gemini/enterprise/docs/invoke-agent-streamassist
---

# Invoke a registered agent with streamAssist

To call a specific registered agent of a Gemini Enterprise app (formerly Agentspace), supply the optional `agentsSpec` field in a `streamAssist` REST request or client library call. The assistant routes the query directly to that agent and preserves session context across turns. The agent list is served on `v1alpha`; the `streamAssist` call itself uses `v1`. Supported agent types: Core Assistant, Deep Research, Workflow Builder chat agents (formerly low-code), and Workflow Builder workflows. The source states that the `v1` `streamAssist` API does not support headless invocation of custom ADK, A2A and Dialogflow agents registered in a Gemini Enterprise app; to call one, use its A2A endpoint (https://docs.cloud.google.com/gemini/enterprise/docs/invoke-agent-a2a).

## Signature / Usage

### Find the app ID (engine) and location

The `ENGINE_ID` segment of the engine `name` is the `APP_ID` required in the call.

Adapted (not in the official docs): the hostname is `ENDPOINT_LOCATION-discoveryengine.googleapis.com` instead of the source's `LOCATION-discoveryengine.googleapis.com`, so that the resource path keeps `locations/LOCATION` (for example `locations/global`) while the host follows the source's rule for `global` apps (`discoveryengine.googleapis.com`; see the placeholder table). Also, the access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `set +a` turns off `set -a` (allexport) inherited from your shell, so values assigned in the subshell are not exported to `curl` and the other commands. `-q` comes first so that curl does not read `.curlrc`, whose `trace` option could write the request headers to a file. The whole command runs in a subshell that starts with `set +x`, so shell tracing (`set -x`) does not print the token, and `TOKEN` does not stay in your shell. `unset` at its start also drops an `export` of the variables it sets in your shell, so their new values are not put in the environment of `curl` and the other commands it runs.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X GET \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
-H "Content-Type: application/json" \
"https://ENDPOINT_LOCATION-discoveryengine.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/default_collection/engines" )
```

Not in the official docs: `engines.list` returns all engines of the collection in one response; paging is not available (in the `discoveryengine` `v1`, `v1beta` and `v1alpha` Discovery documents, the `pageToken` and `pageSize` parameters are "Optional. Not supported." and `ListEnginesResponse.nextPageToken` is "Not supported.", while `engines` is "All the customer's Engines.").

### Find the agent ID

The `agentId` is the final segment of the agent's full resource name:

```text
projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/assistants/{assistant}/agents/{AGENT_ID}
```

List the registered agents on the `v1alpha` endpoint:

Adapted (not in the official docs): the hostname is `ENDPOINT_LOCATION-discoveryengine.googleapis.com` instead of the source's `LOCATION-discoveryengine.googleapis.com`, so that the resource path keeps `locations/LOCATION` (for example `locations/global`) while the host follows the source's rule for `global` apps (`discoveryengine.googleapis.com`; see the placeholder table). Also, the access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `set +a` turns off `set -a` (allexport) inherited from your shell, so values assigned in the subshell are not exported to `curl` and the other commands. `-q` comes first so that curl does not read `.curlrc`, whose `trace` option could write the request headers to a file. The whole command runs in a subshell that starts with `set +x`, so shell tracing (`set -x`) does not print the token, and `TOKEN` does not stay in your shell. `unset` at its start also drops an `export` of the variables it sets in your shell, so their new values are not put in the environment of `curl` and the other commands it runs.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X GET \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
-H "Content-Type: application/json" \
"https://ENDPOINT_LOCATION-discoveryengine.googleapis.com/v1alpha/projects/PROJECT_ID/locations/LOCATION/collections/default_collection/engines/APP_ID/assistants/default_assistant/agents" )
```

Not in the official docs: `agents.list` returns one page of agents; `pageSize` is "Optional. Maximum number of Agents to return. If unspecified, defaults to 100." If the response has `nextPageToken`, repeat the same request with the query parameter `pageToken` set to that value (`?pageToken=NEXT_PAGE_TOKEN`) until the agent is found or `nextPageToken` is absent ("If this field is omitted, there are no subsequent pages."; `discoveryengine` `v1alpha` Discovery document).

### Request body

Omit `session` on the first call; to continue a conversation, set it to `sessionInfo.session` from the previous response (the source: "If you omit the `session` field or specify `-` as the session ID, the API generates a new, isolated session automatically." and "pass the `session` string from `sessionInfo` in subsequent requests"). The first REST example below has no `session`; see "Continue the conversation in the same session".

```json
{
  "query": {
    "text": "QUERY_TEXT"
  },
  "session": "SESSION_RESOURCE_NAME",
  "agentsSpec": {
    "agentSpecs": [
      {
        "agentId": "AGENT_ID"
      }
    ]
  }
}
```

### Call streamAssist (REST)

Run the command by itself and type the question on one line at the prompt (`QUERY_TEXT`, for example `List all contact cards.`); `jq` (required) encodes it as a JSON string, and nothing is sent if the input ends first or the line is empty. When you paste, paste the command alone: a line pasted together with it is read as the question. In a script run as `bash script.sh`, `read` reads the standard input of the script, not the next line of the script (that line runs as a command, and with no input nothing is sent), so pass the question on standard input (it must be a single line: only the first line of the input is read and sent; that line must end with a newline, because `read` fails on a last line without one), for example `printf '%s\n' "$QUERY_TEXT" | bash script.sh`, or `bash script.sh <<'EOF'` followed by the question and a line `EOF`.

Adapted (not in the official docs): the request body is built with `printf '%s\n' ... | jq -Rn '[inputs] as [...] | {...}'` from the question read by `IFS= read -r QUERY_TEXT`, rejected with `[ -n ... ]` when empty, and sent on standard input with `--data @-`, instead of the source's `"text": "List all contact cards."` inside the single-quoted `-d '{...}'` argument, so an apostrophe, double quote or backslash in the question cannot break the shell quoting or the JSON; every other field is unchanged. `printf` is a shell builtin, so the question reaches `jq` on standard input, not in its arguments, and a `jq` error stops the command before `curl` runs. Also, the hostname is `ENDPOINT_LOCATION-discoveryengine.googleapis.com` instead of the source's `LOCATION-discoveryengine.googleapis.com`, so that the resource path keeps `locations/LOCATION` (for example `locations/global`) while the host follows the source's rule for `global` apps (`discoveryengine.googleapis.com`; see the placeholder table). Also, the access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments. `--no-buffer` prints streamed chunks as they arrive. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `set +a` turns off `set -a` (allexport) inherited from your shell, so values assigned in the subshell are not exported to `curl` and the other commands. `-q` comes first so that curl does not read `.curlrc`, whose `trace` option could write the request headers to a file. The whole command runs in a subshell that starts with `set +x`, so shell tracing (`set -x`) does not print the token, and `TOKEN` does not stay in your shell. `unset` at its start also drops an `export` of the variables it sets in your shell, so their new values are not put in the environment of `curl` and the other commands it runs. Each `read` is preceded by `printf '%s: ' NAME >&2` (`(hidden)` before a secret read with `-s`), so the field name is shown as a prompt on standard error and never reaches standard output or the request body.

```bash
( set +x; set +a; unset TOKEN QUERY_TEXT BODY; printf '%s: ' QUERY_TEXT >&2 && IFS= read -r QUERY_TEXT && [ -n "$QUERY_TEXT" ] && BODY=$(printf '%s\n' "$QUERY_TEXT" |
jq -Rn '[inputs] as [$query_text] | {
    "query": {
      "text": $query_text
    },
    "agentsSpec": {
      "agentSpecs": [
        {
          "agentId": "AGENT_ID"
        }
      ]
    }
  }') &&
TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
printf '%s' "$BODY" |
curl -q --fail-with-body --no-buffer -X POST \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
-H "Content-Type: application/json" \
"https://ENDPOINT_LOCATION-discoveryengine.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/default_collection/engines/APP_ID/assistants/default_assistant:streamAssist" \
--data @- )
```

### Call streamAssist (Python)

Adapted (not in the official docs): the loop also skips replies whose `grounded_content.content.thought` is true, as the sample's own comment says (`AssistantContent.thought` in the `discoveryengine` `v1` Discovery document: "Optional. Indicates if the part is thought from the model."). During the loop it keeps, as `final_answer`, the `answer` of the last response that has an `answer` with a `state` other than `STATE_UNSPECIFIED`, so a later chunk that carries only `sessionInfo` or `assistToken` does not reset the state; after the loop it checks that answer's `state` (Discovery `AssistAnswer.state`: "Assist operation has failed." / "Assist operation has been skipped."), raising on `FAILED` and printing its `assist_skipped_reasons` on `SKIPPED`. These names match `google-cloud-discoveryengine` 0.20.7 (`google/cloud/discoveryengine_v1/types/assist_answer.py`: `AssistAnswer.state` is the `State` `proto.Enum` with `STATE_UNSPECIFIED = 0`, `FAILED` and `SKIPPED`, and `assist_skipped_reasons` is a repeated `AssistSkippedReason`; `AssistAnswer` is exported by `google.cloud.discoveryengine_v1`), and `"answer" in response` uses proto-plus `Message.__contains__` ("Return True if this field was set to something non-zero on the wire.", proto-plus 1.29.0 `proto/message.py`).

```python
# Install library: pip install google-cloud-discoveryengine
from google.api_core.client_options import ClientOptions
from google.cloud import discoveryengine_v1 as discoveryengine

# TODO(developer): Replace placeholder values with your project and agent details.
project_id = "PROJECT_ID"
location = "LOCATION"          # For example: "us", "eu", or "global"
engine_id = "APP_ID"
agent_id = "AGENT_ID"          # The numeric agent ID
query_text = "List all contact cards."

client_options = (
    ClientOptions(api_endpoint=f"{location}-discoveryengine.googleapis.com")
    if location != "global"
    else None
)
client = discoveryengine.AssistantServiceClient(client_options=client_options)

assistant_path = client.assistant_path(
    project=project_id,
    location=location,
    collection="default_collection",
    engine=engine_id,
    assistant="default_assistant",
)

request = discoveryengine.StreamAssistRequest(
    name=assistant_path,
    query=discoveryengine.Query(text=query_text),
    agents_spec=discoveryengine.StreamAssistRequest.AgentsSpec(
        agent_specs=[
            discoveryengine.StreamAssistRequest.AgentsSpec.AgentSpec(
                agent_id=agent_id,
            )
        ]
    ),
)

final_answer = None
for response in client.stream_assist(request=request):
    for reply in response.answer.replies:
        # Filter out model reasoning fragments (thought: true)
        if hasattr(reply, "grounded_content") and reply.grounded_content.content and not reply.grounded_content.content.thought:
            print(reply.grounded_content.content.text, end="", flush=True)
    if "answer" in response and response.answer.state != discoveryengine.AssistAnswer.State.STATE_UNSPECIFIED:
        final_answer = response.answer

print()
if final_answer is not None and final_answer.state == discoveryengine.AssistAnswer.State.FAILED:
    raise RuntimeError("streamAssist answer state: FAILED")
if final_answer is not None and final_answer.state == discoveryengine.AssistAnswer.State.SKIPPED:
    print("Skipped:", [r.name for r in final_answer.assist_skipped_reasons])
```

### Continue the conversation in the same session

Pass the `session` string from `sessionInfo` of the previous response.

Run the command by itself and type the question on one line at the prompt (`QUERY_TEXT`, for example `Who is John Doe?`); `jq` (required) encodes it as a JSON string, and nothing is sent if the input ends first or the line is empty. When you paste, paste the command alone: a line pasted together with it is read as the question. In a script run as `bash script.sh`, `read` reads the standard input of the script, not the next line of the script (that line runs as a command, and with no input nothing is sent), so pass the question on standard input (it must be a single line: only the first line of the input is read and sent; that line must end with a newline, because `read` fails on a last line without one), for example `printf '%s\n' "$QUERY_TEXT" | bash script.sh`, or `bash script.sh <<'EOF'` followed by the question and a line `EOF`.

Adapted (not in the official docs): the request body is built with `printf '%s\n' ... | jq -Rn '[inputs] as [...] | {...}'` from the question read by `IFS= read -r QUERY_TEXT`, rejected with `[ -n ... ]` when empty, and sent on standard input with `--data @-`, instead of the source's `"text": "Who is John Doe?"` inside the single-quoted `-d '{...}'` argument, so an apostrophe, double quote or backslash in the question cannot break the shell quoting or the JSON; every other field is unchanged. `printf` is a shell builtin, so the question reaches `jq` on standard input, not in its arguments, and a `jq` error stops the command before `curl` runs. Also, the hostname is `ENDPOINT_LOCATION-discoveryengine.googleapis.com` instead of the source's `LOCATION-discoveryengine.googleapis.com`, so that the resource path keeps `locations/LOCATION` (for example `locations/global`) while the host follows the source's rule for `global` apps (`discoveryengine.googleapis.com`; see the placeholder table). Also, the access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments. `--no-buffer` prints streamed chunks as they arrive. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `set +a` turns off `set -a` (allexport) inherited from your shell, so values assigned in the subshell are not exported to `curl` and the other commands. `-q` comes first so that curl does not read `.curlrc`, whose `trace` option could write the request headers to a file. The whole command runs in a subshell that starts with `set +x`, so shell tracing (`set -x`) does not print the token, and `TOKEN` does not stay in your shell. `unset` at its start also drops an `export` of the variables it sets in your shell, so their new values are not put in the environment of `curl` and the other commands it runs. Each `read` is preceded by `printf '%s: ' NAME >&2` (`(hidden)` before a secret read with `-s`), so the field name is shown as a prompt on standard error and never reaches standard output or the request body.

```bash
( set +x; set +a; unset TOKEN QUERY_TEXT BODY; printf '%s: ' QUERY_TEXT >&2 && IFS= read -r QUERY_TEXT && [ -n "$QUERY_TEXT" ] && BODY=$(printf '%s\n' "$QUERY_TEXT" |
jq -Rn '[inputs] as [$query_text] | {
    "session": "projects/PROJECT_ID/locations/LOCATION/collections/default_collection/engines/APP_ID/sessions/SESSION_ID",
    "query": {
      "text": $query_text
    },
    "agentsSpec": {
      "agentSpecs": [
        {
          "agentId": "AGENT_ID"
        }
      ]
    }
  }') &&
TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
printf '%s' "$BODY" |
curl -q --fail-with-body --no-buffer -X POST \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
-H "Content-Type: application/json" \
"https://ENDPOINT_LOCATION-discoveryengine.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/default_collection/engines/APP_ID/assistants/default_assistant:streamAssist" \
--data @- )
```

## Options / Props

### At a glance

| Specification | Details |
|---|---|
| API method | `projects.locations.collections.engines.assistants.streamAssist` |
| Endpoint versions | `v1alpha` for discovering agent IDs; `v1` for calling `streamAssist` |
| Key parameter | `agentsSpec.agentSpecs[].agentId` |
| Supported agent types | Core Assistant, Deep Research, Workflow Builder chat agents (formerly low-code), and Workflow Builder workflows |
| Required IAM permission | `discoveryengine.assistants.assist` |
| Required OAuth scope | `https://www.googleapis.com/auth/cloud-platform` |

### Placeholders

| Placeholder | Description |
|---|---|
| `ENDPOINT_LOCATION` | The location prefix of the hostname (added; see Notes): `us` or `eu`. If your app resides in the `global` location, omit the location prefix from the hostname: send the request to `https://discoveryengine.googleapis.com/...` instead of `https://ENDPOINT_LOCATION-discoveryengine.googleapis.com/...`. |
| `LOCATION` | The multi-region of the app in the resource path (`locations/LOCATION`): `global`, `us`, or `eu`. The hostname uses `ENDPOINT_LOCATION` (see Notes for the source's wording). |
| `PROJECT_ID` | The ID of the project that hosts the app (`APP_ID`) in the resource path (`projects/PROJECT_ID`), and the `project_id` of the Python sample. |
| `APP_ID` | Your Gemini Enterprise engine ID. |
| `AGENT_ID` | The numeric agent ID. |

### Request fields

| Field | Type | Description |
|---|---|---|
| `agentsSpec` | object, optional | Specification of agents used to serve the request. |
| `agentsSpec.agentSpecs[]` | array, optional | A list of agent specifications. You can specify multiple agents in this array. |
| `agentsSpec.agentSpecs[].agentId` | string, required within the spec | The ID identifying the registered agent resource. Must conform to RFC-1034 with a maximum length of 63 characters. In this call, pass the numeric ID returned by the agents list call as a string, unchanged; the RFC-1034 wording is the schema's general description, so do not use it to validate these numeric IDs. |

### Response elements

| Element | Description |
|---|---|
| `answer.replies[].groundedContent.content.text` | Incremental response text; concatenate fragments in receipt order. |
| `"thought": true` fragments | The model's internal reasoning; filter out when presenting the final output. |
| `answer.state` | Progresses from `IN_PROGRESS` to `SUCCEEDED` (answer generated), `SKIPPED` (query ignored or bypassed; inspect `assistSkippedReasons`, for example `NON_ASSIST_SEEKING_QUERY_IGNORED` for brief greetings) or `FAILED` (execution error). |
| `sessionInfo.session`, `assistToken` | In the terminal chunk: the session resource name and an `assistToken`. |

### Troubleshooting

| Symptom | Likely cause | Resolution |
|---|---|---|
| HTTP 404 when listing agents | Calling `agents` on the `v1` or `v1beta` endpoint. | Send the list request to the `v1alpha` endpoint instead. |
| Response appears generic despite setting `agentsSpec` | Invalid numeric `agentId`, or the query is too generic to trigger domain behavior. | Confirm the exact numeric ID from the `v1alpha` agent list; send a domain-specific query; check response text for agent-specific wording. |
| No error returned, but target agent did not execute | Malformed `agentId` caused a silent fallback to default orchestration. | Verify that the `agentId` consists of digits only and exactly matches an ID from the registry list. |
| `HTTP 200` with `Confirmation is required to execute the agent.` | The target `agentId` is a registered custom ADK, A2A or Dialogflow agent, which requires interactive hand-off confirmation in `v1` `streamAssist`. | Invoke the agent through its built-in A2A endpoint (`.../agents/AGENT_ID/a2a/v1/message:send` or `message:stream`). |
| Response state returns `SKIPPED` | Input evaluated as a non-assist-seeking query (such as a brief greeting). | Send a substantive task query; inspect `assistSkippedReasons` in the response payload. |
| `HTTP 401` or `HTTP 403 Permission Denied` | Missing OAuth scope, insufficient IAM role, or missing quota project header. | Verify the caller has `discoveryengine.assistants.assist`; ensure OAuth scope includes `cloud-platform`; add `-H "X-Goog-User-Project: PROJECT_ID"` if using ADC. |
| `HTTP 403` with `Only the agent owner or an admin can run a draft of this agent.` | The workflow has never been published, and the caller isn't its owner or an admin. | Publish the workflow in Workflow Builder and share it with the caller. |
| `HTTP 403` with `User does not have permission to access the Agent.` | The workflow isn't shared with the caller. | Share the workflow with the caller. |
| Workflow behaves like an older version | The call runs the published version, not unpublished changes in Workflow Builder. | Publish the workflow. |
| Workflow call ends with `answer.state` `FAILED` and an `INTERNAL` error | The workflow has a manual trigger plus another trigger, or more than one manual trigger. | Keep a single manual trigger. |

## Notes

- Before you begin: enable the Discovery Engine API (`discoveryengine.googleapis.com`); the app (engine) must exist and contain at least one registered agent; grant the runtime caller (user account, federated identity or service account) a least-privilege role that includes `discoveryengine.assistants.assist`, such as Discovery Engine User (`roles/discoveryengine.user`) or Gemini Enterprise User (`roles/discoveryengine.agentspaceUser`, which includes `roles/discoveryengine.user`). With a custom role for an agent that searches attached data stores, also include `discoveryengine.servingConfigs.search` (and `serviceusage.services.use` on the quota project when sending `X-Goog-User-Project`). If the target agent is restricted to specific users, share it with the caller. With Application Default Credentials send the quota project header `-H "X-Goog-User-Project: PROJECT_ID"`.
- Caution (source): avoid granting `roles/discoveryengine.editor` or `roles/discoveryengine.agentspaceAdmin` to runtime caller principals; those roles include `discoveryengine.agents.manage`, which bypasses restricted per-agent sharing controls across all agents in the app. The one-time commands that look up the app ID and agent ID need an administrator or developer with `discoveryengine.engines.list` (for example `roles/discoveryengine.viewer`) and `discoveryengine.agents.manage` (or look the IDs up in the Google Cloud console); don't run your application as that identity.
- The source says: "`LOCATION` : The multi-region for both the hostname and resource path (`global`, `us`, or `eu`). If your app resides in the `global` location, omit the location prefix from the hostname (`discoveryengine.googleapis.com`)." The engine ID typically has a numeric suffix (for example `my-app_1234567890`).
- Registered agents use a long numeric ID (for example `15492003793394502655`). The `agents` collection is served only on `v1alpha`; listing it on `v1` or `v1beta` returns HTTP `404 Not Found`. Each agent resource has `name`, `displayName`, `state` (such as `ENABLED` or `PRIVATE`) and a definition object (such as `a2aAgentDefinition`, `lowCodeAgentDefinition` or `workflowAgentDefinition`).
- If the `session` field is omitted or the session ID is `-`, the API generates a new, isolated session.
- Calling a workflow: send the same request with the workflow's ID as `agentId`; each call starts a manual run. The published version runs (unpublished changes do not affect callers; a never-published workflow runs its draft). The owner and admins can call it; other users can call a published workflow after it is shared with them; only the owner or an admin can call a never-published workflow (others get `HTTP 403`). The workflow must have exactly one manual trigger. You cannot set the manual trigger's input variables through `streamAssist`: a required input makes the run fail even with a default value, optional inputs are empty and defaults are not applied; the query text is passed to the workflow's LLM nodes.
- Limitations: the `v1` `streamAssist` API does not support headless invocation of custom ADK, A2A and Dialogflow agents registered in a Gemini Enterprise app; requests pause at the initial agent hand-off and return "Confirmation is required to execute the agent." Custom agents registered in Gemini Enterprise, including ADK agents that do not implement a standalone A2A server, are A2A-compatible by default; invoke them directly through their A2A endpoint: https://docs.cloud.google.com/gemini/enterprise/docs/invoke-agent-a2a. `streamAssist` is optimized for conversational queries and read-only retrieval over connectors; programmatic execution of mutative tools and actions (such as email drafting, calendar event creation or chat messaging) is not supported and may result in silent failures or ungrounded execution loops. If an agent relies on internal connectors or data stores (such as Document Q&A agents), invoking it without configured data sources returns a "no data sources configured" response rather than an API error.
- Corrected from the official docs: the REST examples write the host as `"https://LOCATION-discoveryengine.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/..."` (and `/v1alpha/` for the agent list), with the same `LOCATION` in the host and the path. Substituting `global` gives `global-discoveryengine.googleapis.com`, which contradicts the source's own instruction to omit the prefix for `global` apps (as the Python sample does with `if location != "global"`). The host prefix is the separate placeholder `ENDPOINT_LOCATION`.
- Corrected from the official docs: the Python sample's comment says "Filter out model reasoning fragments (thought: true)", but the source's condition is `if hasattr(reply, "grounded_content") and reply.grounded_content.content:`, which prints thought fragments too. The condition adds `and not reply.grounded_content.content.thought` (`AssistantContent.thought` in the `discoveryengine` `v1` Discovery document; `google-cloud-discoveryengine` is not pinned for this skill set, so the attribute name follows the REST field `thought`).
- The twin's REST call and Python blocks end with a whitespace-only line, which is omitted here. The Python sample uses the `google-cloud-discoveryengine` client library (`discoveryengine_v1`).
- Source inconsistency (global host): the app IAM and ADK / A2A registration pages use `https://global-discoveryengine.googleapis.com/...` for a `global` app, while this page says "If your app resides in the `global` location, omit the location prefix from the hostname (`discoveryengine.googleapis.com`)." The Discovery documents' `rootUrl` is `https://discoveryengine.googleapis.com/`. This page follows its own rule (`ENDPOINT_LOCATION` is `us` or `eu`; see the Corrected line above); the other pages keep `global-` as written.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). `--fail-with-body` (curl 7.76.0 or later) is added so that an HTTP 4xx/5xx response exits non-zero. The command runs in a subshell that starts with `set +x`, so `set -x` tracing does not print the token, and `TOKEN` does not stay in the calling shell. `unset` at its start also drops an `export` of the variables it sets in the calling shell, so their values are not put in the environment of `curl` and the other commands.
- Adapted from the official docs: the commands that read values print each field name as a prompt on standard error (`printf '%s: ' NAME >&2`, `(hidden)` for a secret read with `-s`) before each `read`; the source commands take no input.
- Corrected from the official docs: the source's streamAssist REST requests write `"query": { "text": "List all contact cards." }` and, in the session request, `"query": { "text": "Who is John Doe?" }` inside the single-quoted `curl -d '{...}'` body. A question that contains an apostrophe ends the shell quoting, and `"` or `\` breaks the JSON, so the question is read with `IFS= read -r QUERY_TEXT`, passed to `jq -Rn` on standard input by the `printf` builtin (not as an argument) and sent with `--data @-`.
- Adapted from the official docs: the source defines `PROJECT_ID` as "Your Google Cloud project ID"; here the definition names the project that hosts the app in the resource path.
- Adapted from the official docs: the Python sample only prints the replies of each response. The added state check keeps the last `answer` whose `state` is set, because a response that has no `answer` returns the default `AssistAnswer` (state `STATE_UNSPECIFIED`, no skipped reasons) from proto-plus; checked with stub responses built from the `google-cloud-discoveryengine` 0.20.7 `StreamAssistResponse` type (proto-plus 1.29.0, protobuf 7.36.2), no request sent.
- `session` (request field; the source's field reference lists only the `agentsSpec` fields, so it is not added to the Request fields table): `StreamAssistRequest.session` in the `discoveryengine` `v1` Discovery document is "Optional. The session to use for the request. If specified, the assistant has access to the session history, and the query and the answer are stored there. If `-` is specified as the session ID, or it is left empty, then a new session is created with an automatically generated ID. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/sessions/{session}`". Omit it on the first call, and on later calls set it to `sessionInfo.session` from the previous response.
- Not in the official docs: the sentence after the `engines.list` example says that one call returns all engines, because the `discoveryengine` Discovery documents (`v1`, `v1beta`, `v1alpha`) mark its paging fields "Not supported."; the source does not mention paging.
- Not in the official docs: the paging sentence after the `agents.list` example (repeat with `pageToken` while the response has `nextPageToken`) is added here; the source calls the list once. Field names and descriptions are from the `discoveryengine` `v1alpha` Discovery document (`engines.assistants.agents.list`, `ListAgentsResponse.nextPageToken`).
- Source: https://docs.cloud.google.com/gemini/enterprise/docs/invoke-agent-streamassist (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: every `curl` call starts with `-q`, because the curl manual says for `-q, --disable` "If used as the first parameter on the command line, the curlrc config file is not read or used." (`man curl`, curl 8.7.1); without it, a `trace` or `trace-ascii` line in `.curlrc` writes the request headers, including the token or API key, to a file (checked with curl 8.7.1 against a local 127.0.0.1 server).
- Adapted from the official docs: the subshell starts with `set +a` because it inherits `set -a` from the calling shell. With it on, in bash "Each variable or function that is created or modified is given the export attribute and marked for export to the environment of subsequent commands." (`man bash`, GNU bash 5.3.9), and in zsh "All parameters subsequently defined are automatically exported." (`ALL_EXPORT`, `man zshoptions`, zsh 5.9), so `TOKEN`, `API_KEY` or `BODY` would reach the environment of `curl` and `jq`.

## Related

- [register-and-manage-an-a2a-agent.md](./register-and-manage-an-a2a-agent.md)
- [register-and-manage-an-adk-agent.md](./register-and-manage-an-adk-agent.md)
- [share-custom-agents.md](./share-custom-agents.md)
