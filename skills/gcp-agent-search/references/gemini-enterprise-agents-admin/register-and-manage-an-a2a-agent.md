---
source: https://docs.cloud.google.com/gemini/enterprise/docs/register-and-manage-an-a2a-agent
---

# Register and manage an A2A agent in Gemini Enterprise

Preview. Administrators connect agents built with the Agent2Agent (A2A) Protocol and hosted on any platform to a Gemini Enterprise app (formerly Agentspace), making them available in the Gemini Enterprise web app. This page covers prerequisites, how Gemini Enterprise authenticates with the agent (Cloud Run IAM header, end-user OAuth 2.0, 3-legged OAuth with Agent Identity auth manager), securing the endpoint with Apigee, and registration through the Discovery Engine REST API (`v1alpha`).

## Signature / Usage

### Grant Cloud Run Invoker to the Discovery Engine service agent

Needed if the A2A agent is hosted on Cloud Run, uses a default `.run.app` URL directly, and requires authentication (not when Cloud Run is behind Apigee, a load balancer or a custom domain).

Adapted (not in the official docs): the source wraps the placeholders in `<var>` tags inside the command; they are plain upper-case placeholders here. The source grants the role on the whole project with `gcloud projects add-iam-policy-binding PROJECT_ID`, which lets the service agent invoke every Cloud Run service in the project; the command is scoped to the agent's Cloud Run service with `gcloud run services add-iam-policy-binding SERVICE_NAME --project=PROJECT_ID --region=REGION` (gcloud 593.0.0 help), where `SERVICE_NAME` is the Cloud Run service that hosts the agent and `REGION` its region. The source's `PROJECT_ID` and `PROJECT_NUMBER` are renamed `CLOUD_RUN_PROJECT_ID` (the project of that Cloud Run service, for `--project`) and `APP_PROJECT_NUMBER` (the number of the project that hosts the Gemini Enterprise app, whose Discovery Engine service agent is the `--member`), because the two projects can differ (see the Cloud Run Invoker placeholders table and Notes).

```bash
gcloud run services add-iam-policy-binding SERVICE_NAME \
   --project="CLOUD_RUN_PROJECT_ID" \
   --region="REGION" \
   --member="serviceAccount:service-APP_PROJECT_NUMBER@gcp-sa-discoveryengine.iam.gserviceaccount.com" \
   --role="roles/run.invoker"
```

### Agent card JSON (Console)

The `"protocolVersion": "0.3"` below is what this direct-registration page shows; importing an agent through Agent Registry needs `0.3.0` instead (see Notes).

```json
{
  "protocolVersion": "0.3",
  "name": "Hello World Agent",
  "description": "Just a hello world agent",
  "url": "https://example.com/myagent",
  "iconUrl": "data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iOTkiIGhlaWdodD0iOTkiIHN0eWxlPSJiYWNrZ3JvdW5kLWNvbG9yOmdyYXk7IiB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciPjxwYXRoIGQ9Ik0zMyAwaDMzdjMzSDMzeiBNMCAzM2gzM3YzM0gweiBNNjYgMzNoMzN2MzNINjZ6IE0zMyA2NmgzM3YzM0gzM3oiIGZpbGw9ImJsdWUiLz48L3N2Zz4=",
  "version": "1.0.0",
  "capabilities": {
  },
  "skills": [
    {
      "id": "data-analysis",
      "name": "Data Analysis",
      "description": "Data analysis",
      "tags": []
    }
  ],
  "defaultInputModes": [
    "text/plain"
  ],
  "defaultOutputModes": [
    "text/plain"
  ]
}
```

### Register an A2A agent (REST)

Uses the `agents.create` method (`v1alpha`) with the required fields only. If you added an authorization resource (see Notes), add `"authorizationConfig": {"agentAuthorization": "projects/PROJECT_ID/locations/LOCATION/authorizations/AUTH_ID"}` to the body next to `a2aAgentDefinition`; without OAuth, leave it out.

Run the command by itself and type each value on its own line at the prompts, in this order: `AGENT_NAME`, `AGENT_DISPLAY_NAME`, `AGENT_DESCRIPTION`, `PROTOCOLVERSION`, `AGENT_URL`, `AGENT_VERSION`, `INPUT_MODE`, `OUTPUT_MODE`, then `CAPABILITIES` as one line of JSON object (for example `{"streaming": true}`) and `SKILLS` as one line of JSON array of `AgentSkill` objects. `jq` (required) builds the Agent Card, serializes it to the `jsonAgentCard` string and encodes the other values as JSON strings; nothing is sent if a value is missing or empty, if `PROTOCOLVERSION` is not `0.3` or `0.3.` plus digits (the card uses the 0.3 form; for an A2A 1.0 agent, give its 0.3-compatible URL as `AGENT_URL`, see Notes), if `CAPABILITIES` is not a JSON object, or if `SKILLS` is not a JSON array of objects. When you paste, paste the command alone: lines pasted together with it are read as values. In a script run as `bash script.sh`, `read` reads the standard input of the script, not the next lines of the script (they run as commands, and with no input nothing is sent), so pass the 10 values on standard input, one per line in the order above (each value must be a single line: a value with a line break shifts the values after it, and input after the last value is not read; the last line must end with a newline, because `read` fails on a last line without one), for example `printf '%s\n' "$AGENT_NAME" "$AGENT_DISPLAY_NAME" "$AGENT_DESCRIPTION" "$PROTOCOLVERSION" "$AGENT_URL" "$AGENT_VERSION" "$INPUT_MODE" "$OUTPUT_MODE" "$CAPABILITIES" "$SKILLS" | bash script.sh`, or `bash script.sh <<'EOF'` followed by the 10 lines and a line `EOF`.

Adapted (not in the official docs): the source writes the request body inside the single-quoted `-d '...'` argument, with `"AGENT_NAME"`, `"AGENT_DISPLAY_NAME"` and `"AGENT_DESCRIPTION"` as placeholders and the Agent Card as a hand-escaped string in `jsonAgentCard`. Here the card is built with `jq -cRn` (same field names and order; `PROTOCOLVERSION`, `AGENT_URL`, `AGENT_VERSION`, `INPUT_MODE` and `OUTPUT_MODE` are read and passed in; `CAPABILITIES` and `SKILLS` now take a whole JSON object and array, parsed with `fromjson`) and passed in as the string `$card`, the outer body is built the same way with `printf '%s\n' ... | jq -Rn '[inputs] as [...] | ...'` from values read by one `IFS= read -r` each and sent with `--data @-`, so apostrophes, double quotes and backslashes cannot break the shell quoting, the JSON or the card string. Before anything is sent, `[ -n ... ]` rejects an empty string value, `case` accepts only `0.3` or `0.3.` plus digits as `PROTOCOLVERSION`, and the card step stops with `error(...)` (non-zero exit, so the `&&` chain ends) when `CAPABILITIES` is not an object or `SKILLS` is not an array of objects; `fromjson` itself rejects text that is not JSON. `printf` is a shell builtin, so these values reach `jq` on standard input, not in its arguments (the process list). The `authorizationConfig` object is removed from this required-fields example (see the sentence above for when to add it). The body is built in its own step (`BODY=$(... | jq ...) &&`) and piped to `curl` with the `printf` builtin, so a `jq` error stops the command before `curl` runs. Also, the access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `set +a` turns off `set -a` (allexport) inherited from your shell, so values assigned in the subshell are not exported to `curl` and the other commands. `-q` comes first so that curl does not read `.curlrc`, whose `trace` option could write the request headers to a file. The whole command runs in a subshell that starts with `set +x`, so shell tracing (`set -x`) does not print the token, and `TOKEN` does not stay in your shell. `unset` at its start also drops an `export` of the variables it sets in your shell, so their new values are not put in the environment of `curl` and the other commands it runs. Each `read` is preceded by `printf '%s: ' NAME >&2` (`(hidden)` before a secret read with `-s`), so the field name is shown as a prompt on standard error and never reaches standard output or the request body.

```bash
( set +x; set +a; unset TOKEN AGENT_NAME AGENT_DISPLAY_NAME AGENT_DESCRIPTION PROTOCOLVERSION AGENT_URL AGENT_VERSION INPUT_MODE OUTPUT_MODE CAPABILITIES SKILLS CARD BODY; printf '%s: ' AGENT_NAME >&2 && IFS= read -r AGENT_NAME && printf '%s: ' AGENT_DISPLAY_NAME >&2 && IFS= read -r AGENT_DISPLAY_NAME && printf '%s: ' AGENT_DESCRIPTION >&2 && IFS= read -r AGENT_DESCRIPTION &&
printf '%s: ' PROTOCOLVERSION >&2 && IFS= read -r PROTOCOLVERSION && printf '%s: ' AGENT_URL >&2 && IFS= read -r AGENT_URL && printf '%s: ' AGENT_VERSION >&2 && IFS= read -r AGENT_VERSION &&
printf '%s: ' INPUT_MODE >&2 && IFS= read -r INPUT_MODE && printf '%s: ' OUTPUT_MODE >&2 && IFS= read -r OUTPUT_MODE &&
printf '%s: ' CAPABILITIES >&2 && IFS= read -r CAPABILITIES && printf '%s: ' SKILLS >&2 && IFS= read -r SKILLS &&
[ -n "$AGENT_NAME" ] && [ -n "$AGENT_DISPLAY_NAME" ] && [ -n "$AGENT_DESCRIPTION" ] &&
case "$PROTOCOLVERSION" in 0.3) ;; 0.3.|0.3.*[!0-9]*) false ;; 0.3.*) ;; *) false ;; esac && [ -n "$AGENT_URL" ] && [ -n "$AGENT_VERSION" ] &&
[ -n "$INPUT_MODE" ] && [ -n "$OUTPUT_MODE" ] &&
CARD=$(printf '%s\n' "$AGENT_NAME" "$AGENT_DESCRIPTION" "$PROTOCOLVERSION" \
  "$AGENT_URL" "$AGENT_VERSION" "$INPUT_MODE" \
  "$OUTPUT_MODE" "$CAPABILITIES" "$SKILLS" |
jq -cRn '[inputs] as [$agent_name, $agent_description, $protocol_version, $agent_url, $agent_version, $input_mode, $output_mode, $capabilities_text, $skills_text] |
($capabilities_text | fromjson) as $capabilities |
($skills_text | fromjson) as $skills |
if ($capabilities | type) != "object" then error("CAPABILITIES must be a JSON object")
elif ($skills | type) != "array" or any($skills[]; type != "object") then error("SKILLS must be a JSON array of objects")
else {"protocolVersion":$protocol_version,"name":$agent_name,"description":$agent_description,"url":$agent_url,"version":$agent_version,"defaultInputModes":[$input_mode],"defaultOutputModes":[$output_mode],"capabilities":$capabilities,"skills":$skills}
end') &&
BODY=$(printf '%s\n' "$AGENT_NAME" "$AGENT_DISPLAY_NAME" "$AGENT_DESCRIPTION" \
  "$CARD" |
jq -Rn '[inputs] as [$agent_name, $agent_display_name, $agent_description, $card] |
{
  "name": $agent_name,
  "displayName": $agent_display_name,
  "description": $agent_description,
  "a2aAgentDefinition": {
    "jsonAgentCard": $card
  }
}
') &&
TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
printf '%s' "$BODY" |
curl -q --fail-with-body -X POST \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
-H "Content-Type: application/json" \
https://ENDPOINT_LOCATION-discoveryengine.googleapis.com/v1alpha/projects/PROJECT_ID/locations/LOCATION/collections/default_collection/engines/APP_ID/assistants/default_assistant/agents \
--data @- )
```

### Show author and contact information (optional)

Add the agent metadata extension to `capabilities.extensions` of the agent card JSON (in the REST example, pass it as part of the `CAPABILITIES` object, which `jq` serializes into the `jsonAgentCard` string).

```json
{
  "capabilities": {
    "extensions": [
      {
        "uri": "https://www.googleapis.com/gemini-enterprise/a2a/extensions/agent_metadata/v1",
        "params": {
          "authorName": "Example Team",
          "contactEmail": "agent-support@example.com"
        }
      }
    ]
  }
}
```

### 3-legged OAuth with Agent Identity auth manager (ADK + A2A on Agent Runtime)

An ADK A2A agent that uses `GcpAuthProviderScheme` with `McpToolset` to authenticate to an MCP server on behalf of the user:

Adapted (not in the official docs): the source wraps the placeholders inside the Python string literals in backticks (the auth provider `name` and `scopes`, the MCP server `url`, the commented-out `AgentRegistry` lines, and the `name` / `description` / `instruction` / `agent_name` / `id` values of `LlmAgent`, `create_agent_card` and `AgentSkill`); the backticks would become part of the values (a URL or resource name cannot start with a backtick), so they are removed and the placeholders are plain upper-case strings. The source's `PROJECT_ID`, `LOCATION` and `PROJECT_NUMBER` in this Agent Identity code are renamed `RUNTIME_PROJECT_ID`, `RUNTIME_LOCATION` and `RUNTIME_PROJECT_NUMBER`, because on this page the same names also stand for the app's project and multi-region (see the Agent Identity placeholders table).

```python
from a2a.types import AgentInterface, AgentSkill
from a2a.utils.constants import PROTOCOL_VERSION_0_3, PROTOCOL_VERSION_1_0, TransportProtocol
from google.adk.a2a.executor.a2a_agent_executor import A2aAgentExecutor
from google.adk.agents import LlmAgent
from google.adk.artifacts.in_memory_artifact_service import InMemoryArtifactService
from google.adk.auth.credential_manager import CredentialManager
from google.adk.integrations.agent_identity import GcpAuthProvider, GcpAuthProviderScheme
from google.adk.memory.in_memory_memory_service import InMemoryMemoryService
from google.adk.runners import Runner
from google.adk.sessions.in_memory_session_service import InMemorySessionService
from google.adk.tools.mcp_tool.mcp_session_manager import StreamableHTTPConnectionParams
from google.adk.tools.mcp_tool.mcp_toolset import McpToolset
from vertexai.agent_engines.templates.a2a import A2aAgent, create_agent_card

# Redirect URI for Gemini Enterprise user validation
CONTINUE_URI = "https://vertexaisearch.cloud.google.com/validateUserId"

auth_scheme = GcpAuthProviderScheme(
    name="projects/RUNTIME_PROJECT_ID/locations/RUNTIME_LOCATION/authProviders/AUTH_PROVIDER_NAME",
    scopes=["OAUTH_SCOPE"],
    continue_uri=CONTINUE_URI,
)

mcp_tools = McpToolset(
    connection_params=StreamableHTTPConnectionParams(
        url="https://YOUR_MCP_SERVER_URL"
    ),
    auth_scheme=auth_scheme,
)

# Alternatively, if your MCP server is registered in Agent Registry
# with an outbound auth provider binding, use AgentRegistry.get_mcp_toolset:
# from google.adk.integrations.agent_registry import AgentRegistry
# registry = AgentRegistry(project_id="RUNTIME_PROJECT_ID", location="RUNTIME_LOCATION")
# mcp_tools = registry.get_mcp_toolset(
#     mcp_server_name="projects/RUNTIME_PROJECT_ID/locations/RUNTIME_LOCATION/mcpServers/MCP_SERVER_ID",
#     continue_uri=CONTINUE_URI,
# )

adk_agent = LlmAgent(
    model="gemini-2.5-flash",
    name="AGENT_NAME",
    description="AGENT_DESCRIPTION",
    instruction="AGENT_INSTRUCTIONS",
    tools=[mcp_tools],
)

def build_runner() -> Runner:
    # Register GcpAuthProvider inside the deployed worker process
    CredentialManager.register_auth_provider(GcpAuthProvider())
    return Runner(
        app_name=adk_agent.name,
        agent=adk_agent,
        artifact_service=InMemoryArtifactService(),
        session_service=InMemorySessionService(),
        memory_service=InMemoryMemoryService(),
    )

agent_card = create_agent_card(
    agent_name="AGENT_DISPLAY_NAME",
    description="AGENT_DESCRIPTION",
    skills=[
        AgentSkill(
            id="SKILL_ID",
            name="SKILL_NAME",
            description="SKILL_DESCRIPTION",
            tags=[],
        )
    ],
)

agent_card.supported_interfaces = [
    AgentInterface(
        protocol_binding=TransportProtocol.HTTP_JSON,
        protocol_version=PROTOCOL_VERSION_1_0,
        url="",
    ),
    AgentInterface(
        protocol_binding=TransportProtocol.HTTP_JSON,
        protocol_version=PROTOCOL_VERSION_0_3,
        url="",
    ),
]

a2a_agent = A2aAgent(
    agent_card=agent_card,
    agent_executor_builder=lambda: A2aAgentExecutor(runner=build_runner),
)
```

Deploy to Agent Runtime with `identity_type=types.IdentityType.AGENT_IDENTITY`.

Adapted (not in the official docs): the source wraps the placeholders in `<var>` tags inside the code; they are plain upper-case placeholders here. The source's `PROJECT_ID`, `LOCATION` and `PROJECT_NUMBER` in this Agent Identity code are renamed `RUNTIME_PROJECT_ID`, `RUNTIME_LOCATION` and `RUNTIME_PROJECT_NUMBER`, because on this page the same names also stand for the app's project and multi-region (see the Agent Identity placeholders table).

```python
import vertexai
from vertexai import types

client = vertexai.Client(
    project="RUNTIME_PROJECT_ID",
    location="RUNTIME_LOCATION",
    http_options=dict(api_version="v1beta1"),
)

remote_a2a_agent = client.agent_engines.create(
    agent=a2a_agent,
    config={
        "display_name": "AGENT_DISPLAY_NAME",
        "identity_type": types.IdentityType.AGENT_IDENTITY,
        "requirements": [
            "a2a-sdk[http-server]>=1.0.0",
            "google-cloud-aiplatform[agent_engines,adk]>=1.156.0",
            "google-adk[a2a,agent-identity,mcp]>2.7.1",
            "google-genai",
            "httpx",
        ],
    },
)
```

Then grant the Agent Identity User role on the auth provider to the deployed agent's SPIFFE principal.

Adapted (not in the official docs): the source wraps the placeholders in `<var>` tags inside the command; they are plain upper-case placeholders here. The source's `PROJECT_ID`, `LOCATION` and `PROJECT_NUMBER` in this Agent Identity code are renamed `RUNTIME_PROJECT_ID`, `RUNTIME_LOCATION` and `RUNTIME_PROJECT_NUMBER`, because on this page the same names also stand for the app's project and multi-region (see the Agent Identity placeholders table).

```bash
gcloud agent-identity auth-providers add-iam-policy-binding AUTH_PROVIDER_NAME \
    --project="RUNTIME_PROJECT_ID" \
    --location="RUNTIME_LOCATION" \
    --role="roles/agentidentity.user" \
    --member="principal://agents.global.org-ORGANIZATION_ID.system.id.goog/resources/aiplatform/projects/RUNTIME_PROJECT_NUMBER/locations/RUNTIME_LOCATION/reasoningEngines/ENGINE_ID"
```

## Options / Props

### Authentication headers sent by Gemini Enterprise

| Header | Description |
|---|---|
| `X-Serverless-Authorization` | Service-to-service IAM authentication for Cloud Run: Gemini Enterprise generates a Google-signed OIDC ID token for the Discovery Engine service agent (`service-APP_PROJECT_NUMBER@gcp-sa-discoveryengine.iam.gserviceaccount.com`) with the agent URL as audience. Sent only when the agent URL is a default `.run.app` URL; not sent for Apigee, a load balancer or a custom domain. Cloud Run consumes it to verify `roles/run.invoker`. |
| `Authorization` | End-user OAuth 2.0 access or ID token (for example `Bearer USER_OAUTH_TOKEN`), sent when OAuth 2.0 credentials are configured for the agent. Cloud Run forwards it to the container. For A2A agents hosted on Agent Runtime, an OAuth 2.0 authorization resource with the `https://www.googleapis.com/auth/cloud-platform` scope lets Gemini Enterprise authenticate to the Agent Runtime endpoint on behalf of the user. |

### Agent metadata extension `params` (both optional)

| Parameter | Description |
|---|---|
| `authorName` | The name of the person, team or company that built the agent. Shown as **By AUTHOR_NAME** in the agent gallery (only when the agent has no owner name of its own) and as **Author** in the **Agent Info** dialog. Names that contain the word "Google" are not shown. |
| `contactEmail` | An email address where users can reach the author; shown as **Contact** in the **Agent Info** dialog. |

### Cloud Run Invoker placeholders

| Placeholder | Description |
|---|---|
| `SERVICE_NAME` | The Cloud Run service that hosts the A2A agent (added; see Notes). |
| `REGION` | The region of that Cloud Run service (added; see Notes). |
| `CLOUD_RUN_PROJECT_ID` | The ID of the project that contains the Cloud Run service `SERVICE_NAME` (renamed from the source's `PROJECT_ID`; see Notes). When the agent's Cloud Run service and the Gemini Enterprise app are in the same project, it is that project's ID (the same project as `PROJECT_ID` of the register request). |
| `APP_PROJECT_NUMBER` | The number of the project that hosts the Gemini Enterprise app (`APP_ID`), whose Discovery Engine service agent `service-APP_PROJECT_NUMBER@gcp-sa-discoveryengine.iam.gserviceaccount.com` calls the agent (renamed from the source's `PROJECT_NUMBER`; see Notes). In the same-project case, it is the number of the project of `CLOUD_RUN_PROJECT_ID`. The authorization resource request in Notes uses the same project number. |

### Register request placeholders

| Placeholder | Description |
|---|---|
| `ENDPOINT_LOCATION` | The multi-region for the API request: `us`, `eu` or `global`. For the `global` host form, see Notes. |
| `PROJECT_ID` | The ID of the project that hosts the Gemini Enterprise app (`APP_ID`) in the request URL. The optional `authorizationConfig.agentAuthorization` name uses the same project, where the authorization resource is created. |
| `LOCATION` | The multi-region of the app (`APP_ID`) in the request URL, and of the authorization resource: `global`, `us` or `eu`. |
| `APP_ID` | The ID of the app with which to register the agent. |
| `AGENT_NAME` | The unique identifier for the agent. |
| `PROTOCOLVERSION` | The A2A protocol version the agent supports. |
| `AGENT_URL` | The endpoint URL of the agent. |
| `AGENT_VERSION` | The version of the agent. |
| `INPUT_MODE` / `OUTPUT_MODE` | Default input / output media type, for example `text/plain`, `application/json` or `image/png`. |
| `CAPABILITIES` | A JSON object of supported A2A features, for example `"streaming": true` or `"pushNotifications": false`. In the example above, type it as one whole JSON object, for example `{"streaming": true}`. |
| `SKILLS` | A list of `AgentSkill` objects the agent offers. In the example above, type it as one JSON array, for example `[{"id":"chat","name":"Chat Skill","description":"Chat with the Gemini agent.","tags":["chat"]}]`; `jq` escapes it inside the `jsonAgentCard` string. |
| `AUTH_ID` | The authorization resource ID created earlier; used only in the optional `authorizationConfig.agentAuthorization` field. |

### Agent Identity placeholders

| Placeholder | Description |
|---|---|
| `RUNTIME_PROJECT_ID` | The ID of the project where the auth provider is created and the agent is deployed to Agent Runtime (`vertexai.Client`, `--project`, the auth provider `name`). The source writes `PROJECT_ID` for all of them and also for the app's project in the register request; here the name is kept apart from that `PROJECT_ID`, and is the same value only when the agent and the app are in one project. In the commented-out `AgentRegistry` lines, the project of the Agent Registry entry (the source uses the same placeholder). |
| `RUNTIME_LOCATION` | "the region where your auth provider and agent are deployed (for example, `us-central1`)" (source, written `LOCATION`); not the `global` / `us` / `eu` multi-region of the app. In the commented-out `AgentRegistry` lines, the location of the Agent Registry entry. |
| `RUNTIME_PROJECT_NUMBER` | The number of the project of the deployed `reasoningEngines` agent in its SPIFFE principal (source: `PROJECT_NUMBER`, "the number of your Google Cloud project"). |
| `AUTH_PROVIDER_NAME` | The name of your auth provider. |
| `ORGANIZATION_ID` | Your Google Cloud organization ID. |
| `ENGINE_ID` | The resource ID of your deployed `reasoningEngines` agent. |

## Notes

- Preview: this feature is subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms; Pre-GA features are available "as is" and might have limited support.
- Prerequisites: the Gemini Enterprise Admin role, the Discovery Engine API enabled, an existing Gemini Enterprise app, and an agent that uses the A2A protocol that you host and maintain. Gemini Enterprise supports the A2A v0.3 streaming mechanism; if you use A2A v1.0.0 or later, use the SDK compatibility packages (for example `a2acompat/a2av0` for Go or `a2a.compat.v0_3` for Python).
- Model Armor: to secure A2A agents, developers must configure Model Armor using the REST API within the agent's application code. The Model Armor settings in the Google Cloud console for Gemini Enterprise do not automatically protect A2A agents.
- Agent Gateway: traffic to A2A agents added through this method does not go through Agent Gateway, and Agent Gateway policies do not apply.
- The `roles/run.invoker` binding above lets the Discovery Engine service agent of the app's project invoke the agent's Cloud Run service; it is set on that one service, not on the project.
- Adapted from the official docs: the source defines `PROJECT_ID` as "the ID of your project" and `PROJECT_NUMBER` as "the number of your Google Cloud project" for this command, without saying which project when the Cloud Run service and the app are in different projects. The custom MCP server page, which grants the same `roles/run.invoker` role on a Cloud Run service to the same service agent form, says "Replace `PROJECT_NUMBER` with the project number of the Google Cloud project that hosts your Gemini Enterprise app." (see the Source line for that page below). The command therefore uses `APP_PROJECT_NUMBER` for the service agent and `CLOUD_RUN_PROJECT_ID` for the project of the Cloud Run service.
- Corrected from the official docs: the source writes `gcloud projects add-iam-policy-binding <var>PROJECT_ID</var> \` with `--member="serviceAccount:service-<var>PROJECT_NUMBER</var>@gcp-sa-discoveryengine.iam.gserviceaccount.com"` and `--role="roles/run.invoker"`. A project-level binding is inherited by every Cloud Run service in the project, so the command is changed to `gcloud run services add-iam-policy-binding SERVICE_NAME --project="CLOUD_RUN_PROJECT_ID" --region="REGION"` with the same member and role (its placeholder renamed `APP_PROJECT_NUMBER`) (synopsis from the gcloud 593.0.0 help: `gcloud run services add-iam-policy-binding SERVICE --member=PRINCIPAL --role=ROLE [--region=REGION]`).
- `roles/agentidentity.user` (Agent Identity User) is written as in the source. The IAM roles page for Agent Identity lists it: "Grants access to retrieve and exchange credentials from auth providers and authorizations." (https://docs.cloud.google.com/iam/docs/roles-permissions/agentidentity, retrieved 2026-11-27). The gcloud 593.0.0 help for `gcloud agent-identity auth-providers add-iam-policy-binding` uses the same role ID in its example.
- Corrected from the official docs: the source writes placeholders inside the two `gcloud` commands and the Python client example as `<var>PROJECT_ID</var>` (and similar) HTML tags. In the `bash` commands an unquoted `<var>` is parsed as an input redirection, so the tags break the command; in the Python example they are only string content, and they are removed there because the source's own placeholder lists name the same placeholders bare (`PROJECT_ID`, `LOCATION`, `AGENT_DISPLAY_NAME`).
- Corrected from the official docs: the source's ADK A2A sample writes the placeholders inside string literals with backticks, for example `` name="projects/`PROJECT_ID`/locations/`LOCATION`/authProviders/`AUTH_PROVIDER_NAME`", ``, `` scopes=["`OAUTH_SCOPE`"], ``, `` url="`https://YOUR_MCP_SERVER_URL`" ``, `` # registry = AgentRegistry(project_id="`PROJECT_ID`", location="`LOCATION`") `` and `` id="`SKILL_ID`", `` (lines of the `GcpAuthProviderScheme`, `StreamableHTTPConnectionParams`, commented-out `AgentRegistry`, `LlmAgent`, `create_agent_card` and `AgentSkill` calls). Inside a code block the backticks are literal characters, so a value substituted for the placeholder would keep them; they are removed.
- `authorizationConfig`: the source says "If you obtained the authorization details and want the agent to access Google Cloud resources on behalf of the user, add the `authorization_config` field to your JSON resource.", and its example command and result have no `authorizationConfig`. The `discoveryengine.v1alpha` Discovery document describes `Agent.authorizationConfig` as "Optional. The authorizations that are required by the agent."
- `jsonAgentCard`: the `discoveryengine.v1alpha` Discovery document types it as `string` ("Optional. The agent card is a JSON string."), and the source's example command passes the whole card, including `skills`, as a string with escaped quotes. The example above builds the card with `jq -cRn` and lets `jq` produce that escaped string.
- Securing the endpoint: Gemini Enterprise does not use the `securitySchemes` and `security` fields of the agent card to authenticate, does not support the `apiKey` security scheme, and cannot add static API keys or custom header values to requests. With an Apigee API proxy the proxy receives the end-user `Authorization` token but not `X-Serverless-Authorization`: configure OAuth 2.0 for the agent (required), set the agent card `url` to the proxy URL, and validate the token in the proxy (VerifyJWT policy for signed JWT access tokens from third-party providers; for Google OAuth 2.0 `ya29...` opaque tokens use a ServiceCallout policy to call `https://oauth2.googleapis.com/tokeninfo` and verify `aud` and `scope`).
- Not in the official docs: with an Apigee API proxy, the agent card `url` points at the proxy, but a Cloud Run service behind it can still be reached at its own URL, so a service that allows unauthenticated invocation lets a direct request bypass the proxy's token validation. Keep the Cloud Run service from allowing unauthenticated invocation: do not grant `roles/run.invoker` to `allUsers` and do not turn off the Cloud Run Invoker IAM check (`--no-invoker-iam-check`), the two ways that make a service public (https://docs.cloud.google.com/run/docs/authenticating/public), and deploy it with `--no-allow-unauthenticated` (`gcloud run deploy` help, gcloud 593.0.0: "Whether to enable allowing unauthenticated access to the service. This may take a few moments to take effect. Use --allow-unauthenticated to enable and --no-allow-unauthenticated to disable."). For such a private service, two things are required: grant `roles/run.invoker` only to the identity that the Apigee proxy uses to call the backend, and have the proxy send, for that identity, a Google-signed ID token whose audience is the Cloud Run service URL. Per the gcp-run skill's service-to-service page (citing https://docs.cloud.google.com/run/docs/securing/security), when the Invoker IAM check is enabled Cloud Run performs an IAM check on every request before forwarding it to the container, so a request without such a token is rejected before the agent sees it. Gemini Enterprise sends this token itself only for a direct `.run.app` URL (the source: it "generates a Google-signed OIDC ID token for the Discovery Engine service agent (`service-PROJECT_NUMBER@gcp-sa-discoveryengine.iam.gserviceaccount.com`) with your agent URL as the audience, and attaches it in the `X-Serverless-Authorization` header"), and with Apigee "the proxy receives the end-user token in the `Authorization` header but doesn't receive the `X-Serverless-Authorization` header". When the agent also needs the end user's token, configure the proxy to put the Google ID token in `X-Serverless-Authorization` and leave the user token in `Authorization`. Validating that end-user token (in the proxy, and in the agent if it authorizes each user) is a separate requirement for app-level authorization; it does not replace the `roles/run.invoker` grant or the ID token. The source does not describe this header split; the Cloud Run service-to-service page (https://docs.cloud.google.com/run/docs/authenticating/service-to-service) was not fetched for this skill, and the gcp-run skill's service-to-service page summarizes it as: send `X-Serverless-Authorization: Bearer ID_TOKEN` when the app already uses `Authorization` (the signature is removed before the token reaches the container), and when both headers are sent only `X-Serverless-Authorization` is checked. On the Apigee side this is Google authentication for target endpoints (`<Authentication>` with `<GoogleIDToken>` in the target endpoint), named here without a policy; those element names, and which header Apigee writes the token to, are not confirmed in the docs fetched for this page. The source's Apigee section ("Secure an agent endpoint with Apigee") does not state this, and this page has no `--no-allow-unauthenticated` command.
- Not in the official docs: for signed JWT access tokens from a third-party OAuth 2.0 provider, the source only says to use the VerifyJWT policy "to verify the token signature against your provider's public JSON Web Key Set (JWKS) URI and validate the issuer (`iss`) and audience (`aud`) claims". Configure the policy with the issuer of your provider and the audience of this agent (the Apigee policy elements `<Issuer>` and `<Audience>`; their names are not confirmed in the docs fetched for this page), so that a token that the same provider key signed for another service is rejected. Before forwarding to the backend, also check that the token carries the scopes that the requested operation needs. No policy XML is given here.
- 3LO flow: when the agent returns an `adk_request_credential` interrupt (`TASK_STATE_AUTH_REQUIRED`), the web app prompts the user, the auth provider redirects to `https://vertexaisearch.cloud.google.com/validateUserId`, and Gemini Enterprise resumes the conversation. Auth provider settings: add the callback redirect URI `https://agentidentitycredentials.googleapis.com/v1/projects/RUNTIME_PROJECT_ID/locations/RUNTIME_LOCATION/authProviders/AUTH_PROVIDER_NAME/oauthcallback` to the OAuth client (plus `https://vertexaisearch.cloud.google.com/oauth-redirect` if the client is reused for the agent authorization resource) and set the continue URI to `https://vertexaisearch.cloud.google.com/validateUserId`.
- 3LO agent code requirements: include `a2a-sdk[http-server]>=1.0.0`, `google-cloud-aiplatform[agent_engines,adk]>=1.156.0` and `google-adk[a2a,agent-identity,mcp]>2.7.1`; set `continue_uri` to the validation endpoint; call `CredentialManager.register_auth_provider(GcpAuthProvider())` inside the runner builder function; use the built-in `A2aAgentExecutor` (not a custom executor that only checks `event.is_final_response()`); append an `AgentInterface` with `protocol_version=PROTOCOL_VERSION_0_3` and `protocol_binding=TransportProtocol.HTTP_JSON` to `agent_card.supported_interfaces`. After deployment, register the agent via **Custom agent via A2A** or via Agent Registry import with an OAuth 2.0 authorization resource using the `cloud-platform` scope.
- Authorization resource (optional; when the agent must access Google Cloud resources on behalf of a user): create an OAuth client ID (Web application) with the authorized redirect URIs `https://vertexaisearch.cloud.google.com/oauth-redirect` and `https://vertexaisearch.cloud.google.com/static/oauth/oauth.html`, then register it with `POST https://ENDPOINT_LOCATION-discoveryengine.googleapis.com/v1alpha/projects/APP_PROJECT_NUMBER/locations/LOCATION/authorizations?authorizationId=AUTH_ID` (the source writes `projects/PROJECT_NUMBER/...`) and a `serverSideOauth2` object (`clientId`, `clientSecret`, `authorizationUri`, `tokenUri`); that request is omitted here. The registration references it through `authorizationConfig.agentAuthorization`. If the agent is hosted on Agent Runtime, create the authorization with the `cloud-platform` scope (for example `&scope=https%3A%2F%2Fwww.googleapis.com%2Fauth%2Fcloud-platform`).
- Quota: registering an agent consumes one unit of the project's pooled daily agent creation quota (`discoveryengine.googleapis.com/agents_tier_enterprise_regional`): 1 creation per user per day (pooled) per Standard license, 10 per user per day (pooled) per Plus license, 0 for Frontline licenses. Multi-app rollouts can hit `HTTP 429 RESOURCE_EXHAUSTED: Agent creation quota exceeded`.
- The source also documents list (`GET .../assistants/default_assistant/agents`), view (`GET .../agents/AGENT_ID`), update (`agents.patch`: `PATCH .../agents/AGENT_ID` with the same body fields as the register request) and delete (`DELETE .../agents/AGENT_ID`) on `v1alpha`; those blocks are omitted. Delete removes the registration, so try it in a disposable project first. The source also shows Console steps, example command results and an `AuthenticatedFunctionTool` variant of the Python example.
- The source's `agents.create` example is tagged `console` in the twin; the fence above is tagged `bash`. The agent card JSON capabilities example `"capabilities": {\n  }` is copied as written.
- Distance: this is Google's A2A / Agent Runtime integration, not Claude Code or OpenAI Agents.
- Calling the agent: the streamAssist page states that the `v1` `streamAssist` API does not support headless invocation of custom ADK, A2A and Dialogflow agents (requests return "Confirmation is required to execute the agent."), and that registered custom agents are A2A-compatible by default. Call the agent through its A2A endpoint: https://docs.cloud.google.com/gemini/enterprise/docs/invoke-agent-a2a (https://docs.cloud.google.com/gemini/enterprise/docs/invoke-agent-streamassist).
- Source inconsistency (global host): for `ENDPOINT_LOCATION` = `global`, the Gemini Enterprise pages on app IAM policies and ADK / A2A agent registration show example commands with `https://global-discoveryengine.googleapis.com/...`, while the streamAssist page says "If your app resides in the `global` location, omit the location prefix from the hostname (`discoveryengine.googleapis.com`)." The `discoveryengine` `v1` / `v1beta` / `v1alpha` Discovery documents give the `rootUrl` `https://discoveryengine.googleapis.com/`. Both forms are kept as written. `ENDPOINT_LOCATION` (or the `LOCATION` prefix of the host) sets only the hostname; the `locations/...` segment of the resource path is a separate value.
- Corrected from the official docs: the source's register command is `-d '` followed by a body with `"name": "AGENT_NAME"`, `"displayName": "AGENT_DISPLAY_NAME"`, `"description": "AGENT_DESCRIPTION"`, `"jsonAgentCard": "{\"protocolVersion\":\"PROTOCOLVERSION\",...,\"capabilities\":{ CAPABILITIES },\"skills\":[SKILLS]}"` and `"authorizationConfig": {"agentAuthorization": "projects/PROJECT_ID/locations/LOCATION/authorizations/AUTH_ID"}`. Free text with an apostrophe ends the shell quoting, `"` or `\` breaks the JSON, and `SKILLS` objects pasted into the card string must be escaped by hand, so the card and the body are built with `jq` and sent with `--data @-`; the card's other string placeholders (`\"protocolVersion\":\"PROTOCOLVERSION\"`, `\"url\":\"AGENT_URL\"`, `\"version\":\"AGENT_VERSION\"`, `\"defaultInputModes\":[\"INPUT_MODE\"]`, `\"defaultOutputModes\":[\"OUTPUT_MODE\"]` in the source) are read and passed to `jq` on standard input for the same reason (`man jq` 1.7.1: `--raw-input / -R` "each line of text is passed to the filter as a string"; `inputs` "Outputs all remaining inputs, one by one."). The source introduces the command with "The following command uses only the required fields." while it includes `authorizationConfig`, which the Discovery document marks "Optional. The authorizations that are required by the agent." and which the source's own example command leaves out, so it is removed from the example and described as an optional addition.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). `--fail-with-body` (curl 7.76.0 or later) is added so that an HTTP 4xx/5xx response exits non-zero. The command runs in a subshell that starts with `set +x`, so `set -x` tracing does not print the token, and `TOKEN` does not stay in the calling shell. `unset` at its start also drops an `export` of the variables it sets in the calling shell, so their values are not put in the environment of `curl` and the other commands.
- Adapted from the official docs: the commands that read values print each field name as a prompt on standard error (`printf '%s: ' NAME >&2`, `(hidden)` for a secret read with `-s`) before each `read`; the source commands take no input.
- Corrected from the official docs: the register request list defines `LOCATION` as "the multi-region of your data store: `global`, `us`, or `eu`", while the list and view requests of the same page define it as "the multi-region of your app: `global`, `us`, or `eu`"; the value is the `{locationsId}` of the app in `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/assistants/{assistantsId}/agents` (`engines.assistants.agents.create`, `discoveryengine.v1alpha` Discovery document), so it is described as the app's multi-region.
- Source inconsistency (`protocolVersion`): the Agent Card example of this page writes `"protocolVersion": "0.3"`, while the import-govern-agent-registry page of this category says the agent to import "must be registered in Agent Registry with a valid Agent Card. The Agent Card must follow the A2A 0.3.0 specification and explicitly set the `protocolVersion` field to `0.3.0`." (https://docs.cloud.google.com/gemini/enterprise/docs/import-govern-agent-registry). This page does not state which `protocolVersion` values direct registration accepts: it defines `PROTOCOLVERSION` as "the version of the A2A protocol the agent supports" and points to the A2A release notes, and its example command results show `\"protocolVersion\":\"0.3.0\"` inside `jsonAgentCard`. The example is kept as written.
- Source: https://docs.cloud.google.com/gemini/enterprise/docs/register-and-manage-an-a2a-agent (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/gemini/enterprise/docs/invoke-agent-streamassist (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/gemini/enterprise/docs/connectors/custom-mcp-server/set-up-custom-mcp-server (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: every `curl` call starts with `-q`, because the curl manual says for `-q, --disable` "If used as the first parameter on the command line, the curlrc config file is not read or used." (`man curl`, curl 8.7.1); without it, a `trace` or `trace-ascii` line in `.curlrc` writes the request headers, including the token or API key, to a file (checked with curl 8.7.1 against a local 127.0.0.1 server).
- Adapted from the official docs: the subshell starts with `set +a` because it inherits `set -a` from the calling shell. With it on, in bash "Each variable or function that is created or modified is given the export attribute and marked for export to the environment of subsequent commands." (`man bash`, GNU bash 5.3.9), and in zsh "All parameters subsequently defined are automatically exported." (`ALL_EXPORT`, `man zshoptions`, zsh 5.9), so `TOKEN`, `API_KEY` or `BODY` would reach the environment of `curl` and `jq`.

## Related

- [register-and-manage-an-adk-agent.md](./register-and-manage-an-adk-agent.md)
- [import-govern-agent-registry.md](./import-govern-agent-registry.md)
- [share-custom-agents.md](./share-custom-agents.md)
- [invoke-agent-streamassist.md](./invoke-agent-streamassist.md)
