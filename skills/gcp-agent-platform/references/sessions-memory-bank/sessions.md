---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions
---

# Agent Platform Sessions overview

Agent Platform Sessions maintains the history of interactions between a user and agents. Sessions provides definitive sources for long-term memory and conversation context. You can use it through the Agent Development Kit (ADK), where session management is handled automatically once the ADK agent is deployed to Gemini Enterprise Agent Platform, or through direct API calls.

## Signature / Usage

### Create the parent Agent Runtime instance

Sessions and events are child resources of an Agent Runtime (`reasoningEngines`) instance. No code deployment is needed. Requires ADC (gcp-auth.md in overview-setup-sdk). The following snippet is the instance creation code from the Sessions API page; `agentplatform` is the module of the `google-cloud-agentplatform` package (checked at 2.10.0).

```python
import agentplatform

client = agentplatform.Client(
  project="PROJECT_ID",
  location="LOCATION"
)
# If you don't have an Agent Runtime instance already, create an instance.
remote_agent = client.runtimes.create()

# Optionally, print out the Agent Runtime resource name. You will need the
# resource name to interact with Sessions later on.
print(remote_agent.api_resource.name)
```

## Notes

- Core concepts:
  - Session: The chronological sequence of messages and actions (events) for a single, ongoing interaction between a user and your agent system.
  - Event: Stores the content of the conversation and the actions taken by the agents such as function calls. Events support a flexible schema to accommodate custom data and different frameworks.
  - State: Holds temporary data relevant only during the current conversation.
  - Memory: Personalized information that can be accessed across multiple sessions for a particular user, used to personalize responses and ensure cross-session continuity.
- Core functionalities:
  - Starting new conversations: Create new sessions when a user begins an interaction with an agent.
  - Resuming existing conversations: Retrieve a specific session so the agent can resume a paused conversation.
  - Saving progress: Append new interactions (events) to a session's history.
  - Listing conversations: Find the active session threads for a particular user and application.
  - Cleaning up: Delete session objects and their associated data when conversations are finished or no longer needed.
- VPC Service Controls guidelines:
  - Protected operations: Adding Agent Platform API (`aiplatform.googleapis.com`) to a service perimeter protects `CreateSession`, `GetSession`, `ListSessions`, `UpdateSession`, `DeleteSession`, `AppendEvent` and `ListEvents`.
  - Perimeter configuration: Add the project to the service perimeter before you create the parent Agent Runtime instance that hosts your sessions.
  - Private endpoint connectivity: Route requests to `LOCATION-aiplatform.googleapis.com` (or `aiplatform.googleapis.com` for global endpoints) from your VPC network through `restricted.googleapis.com` (`199.36.153.4/30`) or an internal Private Service Connect endpoint for Google APIs. Not in the official docs: for the multi-regions `us` and `eu` the host cannot be made by replacing `LOCATION` in `LOCATION-aiplatform.googleapis.com`; it is `aiplatform.us.rep.googleapis.com` or `aiplatform.eu.rep.googleapis.com`, and `LOCATION` in the path is written as `us` or `eu` (host list before the REST examples in [manage-with-api.md](./manage-with-api.md)).
  - Agent Gateway in Agent-to-Anywhere (egress) mode: Configure the gateway using an agent connectivity template (`AgentConnectivityTemplate`) with `vpcEgress` set to `ALL_TRAFFIC` and private Cloud DNS peering for `googleapis.com.`.
  - Agent Registry allowlist: Register and allowlist the regional and mTLS `Agent Platform API` endpoints in Agent Registry, and grant your agent identity the IAP Egressor (`roles/iap.egressor`) role.
- CMEK limitations:
  - Global endpoint: CMEK cannot be used when Sessions uses the `global` endpoint (`location="global"`), because Cloud KMS requires keys to reside within a geographic data residency boundary.
  - Standalone parent instance: To use CMEK, create a standalone parent instance (without deploying agent runtime code) in a supported regional or multi-regional location with a matching Cloud KMS key (`us` key for `us`, `europe` key for `eu`).
  - Deployed runtime: If the parent instance also deploys an agent on Agent Runtime, you must use a single-region location, because deployed runtimes do not support CMEK on multi-regional endpoints (`us` or `eu`).
  - Key change: Once an instance is created with a Cloud KMS key, you cannot change the key; create a new instance to use a different key.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions (retrieved 2026-11-21; required roles rechecked 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions/manage-with-api (the overview page has no code block of its own).
- Sessions endpoint used by agents behind Agent Gateway: `https://LOCATION-aiplatform.googleapis.com/API_VERSION/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID/sessions`. Not in the official docs: for the multi-regions `us` and `eu` the host cannot be made by replacing `LOCATION` in `LOCATION-aiplatform.googleapis.com`; it is `aiplatform.us.rep.googleapis.com` or `aiplatform.eu.rep.googleapis.com`, and `LOCATION` in the path is written as `us` or `eu` (host list before the REST examples in [manage-with-api.md](./manage-with-api.md)).
- By default Google Cloud encrypts session state and conversation events at rest with Google-owned and Google-managed keys. To use CMEK, specify `encryption_spec` (`kms_key_name`) when you create the parent Agent Runtime instance; all sessions and events under that instance inherit it.
- Agent Runtime was formerly Vertex AI Agent Engine; Sessions is the Agent Platform name for the session service of that product.
- The source also links to Sessions with ADK and to IAM Conditions for Sessions (not in this category).
- Required roles (retrieved 2026-12-24): `roles/aiplatform.user` to create, view or delete an Agent Runtime instance, and `roles/aiplatform.sessionUser` to create and manage sessions and events. For narrower access, `sessionViewer` only gets and lists sessions and lists events, and `sessionEditor` only creates, updates and deletes sessions and appends events (no get or list). `roles/aiplatform.user` doesn't include permissions to access sessions or session events (access-control.md in security-iam-vpc-sc-cmek).

## Related

- [manage-with-api.md](./manage-with-api.md)
- [memory-bank.md](./memory-bank.md)
