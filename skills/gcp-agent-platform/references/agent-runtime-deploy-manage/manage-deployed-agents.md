---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-deployed-agents
---

# Manage Deployed Agents on Agent Runtime

List, get, update and delete deployed agents (the `reasoningEngines` resource) with the Console, the Agent Platform SDK or the REST API. The page also covers telemetry configuration, dashboard metrics and emergency-stop mechanisms for a misbehaving agent.

## Signature / Usage

### List deployed agents

Adapted (not in the official docs): prints only `agent.api_resource.name` and `agent.api_resource.display_name` instead of `print(agent)`, which prints the whole resource including its deployment spec and environment variables.

```python
import agentplatform

client = agentplatform.Client(  # For service interactions via client.runtimes
    project="PROJECT_ID",
    location="LOCATION",
)

for agent in client.runtimes.list():
    print(agent.api_resource.name, agent.api_resource.display_name)
```

Adapted (not in the official docs): filter by `display_name`; as above, only the name and display name are printed instead of `print(agent)`.

```python
for agent in client.runtimes.list(
    config={
        "filter": 'display_name="DISPLAY_NAME"',
    },
):
    print(agent.api_resource.name, agent.api_resource.display_name)
```

REST (`reasoningEngines.list`):

These REST requests send the access token of the gcloud CLI's active account (`gcloud auth print-access-token` without `ACCOUNT`: "If not specified, the current active account will be used."), not the Application Default Credentials (ADC) that the SDK examples use. Run `gcloud auth login` and check the active account with `gcloud auth list` ("shows which account is active"), or use `gcloud auth application-default print-access-token` ("print an access token for your current Application Default Credentials") in its place to send the ADC token (gcloud 593.0.0 help).

Adapted (not in the official docs): added the standard `fields` parameter ("Selector specifying which fields to include in a partial response", Discovery `aiplatform.v1`) so the list returns only names and display names, not each `spec`. Also added `--fail-with-body`, so an HTTP error makes `curl` exit non-zero. The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; `-q` comes first so that curl does not read `.curlrc`, and the command runs in a subshell that starts with `set +x` and `set +a`, so shell tracing does not print the token, it is not exported to `curl`, and `TOKEN` does not stay in your shell.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X GET \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines?fields=reasoningEngines(name,displayName),nextPageToken" )
```

This call returns the first page. While the response has `nextPageToken` ("A token to retrieve the next page of results."), repeat the request with `pageToken=` set to that value added to the query string (`aiplatform.v1` Discovery: `pageToken` "Optional. The standard list page token."; `pageSize` "Optional. The standard list page size.").

### Get a deployed agent

```python
import agentplatform

client = agentplatform.Client(  # For service interactions via client.runtimes
    project="PROJECT_ID",
    location="LOCATION",
)

remote_agent = client.runtimes.get(
    name="projects/PROJECT_ID_OR_NUMBER/locations/LOCATION/reasoningEngines/RESOURCE_ID"
)
```

REST (`reasoningEngines.get`):

Adapted (not in the official docs): added `?fields=name,displayName`, so the response omits `spec` (which can hold environment variables), as in the list example; also added `--fail-with-body`, so an HTTP error makes `curl` exit non-zero instead of looking like success. The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; `-q` comes first so that curl does not read `.curlrc`, and the command runs in a subshell that starts with `set +x` and `set +a`, so shell tracing does not print the token, it is not exported to `curl`, and `TOKEN` does not stay in your shell.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X GET \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID?fields=name,displayName" )
```

### Update a deployed agent

Update one or more fields (at least one). Updating versioned fields creates a new revision. Takes a few seconds to a few minutes.

`agent` and `config` are optional in the general SDK signature (`update`: `agent` "Optional. ... If it is not specified, the existing instance will be used."), because an update can change only `config`, but this example sets `requirements` and `extra_packages`, so it needs `agent` (google-cloud-agentplatform 2.10.0 `update`: "ValueError: If `config.requirements` is specified but `runtime` is None."; not in the official docs); for a class without a `clone()` method, pass an instance on which `set_up()` was never called (see create-a-custom-agent.md in agent-runtime-develop). With `agent=UPDATED_AGENT`, the SDK packages the new agent object again, so `config` needs a staging bucket as for deploying an agent object. The example sets `gcs_dir_name` to `GCS_DIR_NAME`: replace it with a value unique to this update, because without `gcs_dir_name` the SDK writes the artifacts under its default `agent_engine/` prefix (`_DEFAULT_GCS_DIR_NAME` in google-cloud-agentplatform 2.10.0), where another deployment or update to the same bucket overwrites them (Create a staging bucket in setup.md, agent-runtime-develop category). For a metadata-only update (for example `display_name` or `description`), omit `agent`: the existing instance is then used (google-cloud-agentplatform 2.10.0 `Runtimes.update` docstring: "If it is not specified, the existing instance will be used."), and `requirements` and `extra_packages` must be left out too ("requirements must be None if agent is None.", "extra_packages must be None if agent is None."). The agent object is pickled locally and restored in Agent Runtime, so pin the same versions of `google-cloud-aiplatform` (or `google-cloud-agentplatform`) and `cloudpickle` locally and in `requirements`, as `pip freeze` shows them locally (not in the official docs; see Package requirements in deploy-an-agent-configuration.md).

Adapted (not in the official docs): added `"staging_bucket": STAGING_BUCKET,` (a `gs://BUCKET_NAME` URI) and `"gcs_dir_name": "GCS_DIR_NAME",` to `config`, because an update that passes `agent` requires a staging bucket and would otherwise overwrite the artifacts under `agent_engine/`. The comments on `agent=` and `config=` are `# Required.` instead of the source's `# Optional.`, because this example sets `requirements` and `extra_packages`, which need `agent`, and `agent` needs the staging bucket in `config`.

```python
import agentplatform

client = agentplatform.Client(  # For service interactions via client.runtimes
    project="PROJECT_ID",
    location="LOCATION",
)

client.runtimes.update(
    name=RESOURCE_NAME,                    # Required.
    agent=UPDATED_AGENT,                   # Required.
    config={                                                # Required.
        "staging_bucket": STAGING_BUCKET,
        "gcs_dir_name": "GCS_DIR_NAME",
        "requirements": REQUIREMENTS,      # Optional.
        "display_name": "DISPLAY_NAME",    # Optional.
        "description": "DESCRIPTION",      # Optional.
        "extra_packages": EXTRA_PACKAGES,  # Optional.
    },
)
```

REST (`reasoningEngines.patch`) request body, saved as `request.json`:

```json
{
"displayName": "DISPLAY_NAME",
"description": "DESCRIPTION"
}
```

Adapted (not in the official docs): the query parameter is `updateMask=displayName,description` (the name and the JSON field paths of the Discovery document `aiplatform.v1` `reasoningEngines.patch`) instead of the source's `update_mask="display_name,description"` with nested quotes. Also added `--fail-with-body`, so an HTTP error makes `curl` exit non-zero. The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; `-q` comes first so that curl does not read `.curlrc`, and the command runs in a subshell that starts with `set +x` and `set +a`, so shell tracing does not print the token, it is not exported to `curl`, and `TOKEN` does not stay in your shell. Also added `fields=name,done,error`, the system parameter that filters the response (`$fields`, `fields`: "`FieldMask` used for response filtering. If empty, all fields should be returned unless documented otherwise.", https://cloud.google.com/apis/docs/system-parameters), so the printed operation has only its name and the fields that the completion check needs, and not a `response` that can hold the `ReasoningEngine` with `spec` (environment variables).

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X PATCH \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID?updateMask=displayName,description&fields=name,done,error" )
```

The response is a long-running operation; the update has succeeded only when that operation is done without `error` (see Wait for the operation below; not in the official docs).

### Delete a deployed agent

Without `force`, the delete request fails with `FAILED_PRECONDITION` while the agent still has child resources such as sessions and memory, which protects them. Passing `force=True` (`remote_agent.delete(force=True)` or `client.runtimes.delete(name=RESOURCE_NAME, force=True)`, as the source writes it) also deletes those child resources; this cannot be undone, so use it only for an agent whose sessions and memories you intend to delete.

Adapted (not in the official docs): the argument `force=True, # Optional, if the agent has resources (e.g. sessions, memory)` is removed, so the example does not delete sessions and memories by default. The source's `remote_agent.delete()` returns `None`, so it is replaced with `client.runtimes.delete(name=remote_agent.api_resource.name)`, which returns the delete operation, and the operation's `name` is printed for Wait for the operation below; `client` is the `agentplatform.Client` of the next example.

```python
operation = client.runtimes.delete(name=remote_agent.api_resource.name)
print(operation.name)
```

Adapted (not in the official docs): the line `force=True, # Optional, if the agent has resources (e.g. sessions, memory)` is removed from `client.runtimes.delete`, for the same reason. The returned operation is saved in `operation` and its `name` is printed for Wait for the operation below.

```python
import agentplatform

client = agentplatform.Client(  # For service interactions via client.runtimes
    project="PROJECT_ID",
    location="LOCATION",
)

operation = client.runtimes.delete(
    name=RESOURCE_NAME,
)
print(operation.name)
```

Adapted (not in the official docs): added `--fail-with-body`, so an HTTP error makes `curl` exit non-zero instead of looking like success. The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; `-q` comes first so that curl does not read `.curlrc`, and the command runs in a subshell that starts with `set +x` and `set +a`, so shell tracing does not print the token, it is not exported to `curl`, and `TOKEN` does not stay in your shell. Also added `fields=name,done,error`, the system parameter that filters the response (`$fields`, `fields`: "`FieldMask` used for response filtering. If empty, all fields should be returned unless documented otherwise.", https://cloud.google.com/apis/docs/system-parameters), so the printed operation has only its name and the fields that the completion check needs, and not a `response` that can hold the `ReasoningEngine` with `spec` (environment variables).

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X DELETE \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID?fields=name,done,error" )
```

Then wait for the returned operation as shown below; while it has not finished, or if it ends with `error`, the agent may still be running.

### Wait for the operation

Not in the official docs: `reasoningEngines.patch` and `reasoningEngines.delete` return a long-running `Operation`, so a successful HTTP status means only that the operation started; a later failed update, or a delete that has not finished, is not visible in that response. Take the operation's `name` from the response (`projects/.../reasoningEngines/RESOURCE_ID/operations/OPERATION_ID`) and request it with `operations.get` until the response has `"done": true`; then go on only if it has no `error` (with `fields=name,done,error`, a successful operation shows only `name` and `done`) ("If `true`, the operation is completed, and either `error` or `response` is available."). The SDK's `create` and `update` already wait this way, but `client.runtimes.delete` and `remote_agent.delete()` do not (Notes); `client.runtimes.delete` returns the operation, whose `name` you can poll with the request below on `v1beta1` instead of `v1`: that is the API version google-cloud-agentplatform 2.10.0 sends on (`agentplatform/_genai/client.py` builds its API client with google-genai's `Client._get_api_client(vertexai=True, ...)`, and google-genai 3.6.1 `_api_client.py` sets `api_version` to `'v1beta1'` when `GOOGLE_GENAI_API_VERSION` is unset or `beta`, otherwise to its value), as the polling requests for SDK operations in the sessions-memory-bank category do, and `operations.get` (`GET v1beta1/{+name}`) is also in the `aiplatform.v1beta1` Discovery document. Keep `v1` for the operations that the REST update and delete requests above return.

Adapted (not in the official docs): this polling request is not in the source. It uses the same `--fail-with-body`, `TOKEN`, `-H @<(printf ...)`, `-q` and subshell handling as the update and delete requests above; `OPERATION_NAME` is the operation's `name` as returned. Also added `fields=name,done,error`, the system parameter that filters the response (`$fields`, `fields`: "`FieldMask` used for response filtering. If empty, all fields should be returned unless documented otherwise.", https://cloud.google.com/apis/docs/system-parameters), so the printed operation has only its name and the fields that the completion check needs, and not a `response` that can hold the `ReasoningEngine` with `spec` (environment variables).

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     "https://LOCATION-aiplatform.googleapis.com/v1/OPERATION_NAME?fields=name,done,error" )
```

## Options / Props

### Emergency stop mechanisms and propagation times

| Mechanism | Effect on active traffic and sessions | Typical propagation time |
|---|---|---|
| **Delete the deployed agent** ([`runtimes.delete` or `reasoningEngines.delete`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-deployed-agents#delete)) | Terminates all runtime container instances, stops active invocations and streaming sessions (`streamQuery`), and permanently invalidates the agent's SPIFFE identity (`principal://...`). | Immediate as soon as the deletion operation completes (typically seconds to a few minutes). |
| **Reroute revision traffic or archive revisions** ([`trafficSplitManual` or `agent_gateway_config`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-revisions-and-traffic#configure-traffic)) | Shifts 100% of traffic sent to the root agent endpoint to a known-good active revision, or archives existing revisions when updating `spec.deployment_spec.agent_gateway_config` (this changes the agent's Agent Gateway binding and irreversibly archives every existing revision, including a known-good one you may want to roll back to; to stop direct calls to one revision, delete that revision instead, see Notes). Direct requests to a specific active revision resource path continue until that revision is archived or deleted. | Seconds to a few minutes for the update operation to complete. |
| **Apply a deny rule in Unified Access Policies (UAPs) (UAPs) at Agent Gateway** ([enforcement mode: `iamEnforcementMode` removed](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap)) | Blocks outbound tool calls, Model Context Protocol (MCP) requests, and agent-to-agent calls routed through Agent Gateway while keeping the runtime container alive for inspection. Evaluated on new authorization checks; doesn't forcibly terminate open streaming connections unless re-authorized. | Eventually consistent: typically takes effect within 2 minutes, but can take 7 minutes or longer to propagate globally. Group or `principalSet` membership updates can take several minutes to hours to synchronize. |
| **Apply an IAM deny policy or revoke IAM roles** | Blocks the agent identity or attached service account from calling Google Cloud APIs and resources. Evaluated on each API request; doesn't terminate the runtime container itself. Not in the official docs: a deny rule blocks only the permissions, principals and resources it names, minus its exceptions, and revoking a role blocks nothing while another binding (on a parent folder or organization, or through a group) still grants the permission; confirm that the agent's call is denied before you treat it as cut off (Notes). | Eventually consistent: typically takes effect within 2 minutes, and up to 7 minutes or longer (see [Access change propagation](https://docs.cloud.google.com/iam/docs/access-change-propagation)). |
| **Bind a Principal Access Boundary policy** | Blocks the agent identity or attached service account only from accessing Google Cloud resources outside the boundary; calls to resources inside the boundary continue under the existing allow policies. Applies only to the permissions in the policy's enforcement version, and a resource listed by another PAB policy bound to the principal stays eligible (Notes). Evaluated on each API request; doesn't terminate the runtime container itself. | Eventually consistent: typically takes effect within 2 minutes, and up to 7 minutes or longer (see [Access change propagation](https://docs.cloud.google.com/iam/docs/access-change-propagation)). |

### Update request fields

| Name | Type | Default | Description |
|---|---|---|---|
| `updateMask` | — | — | Comma-separated list of fields to update (`update_mask` in the source). |

## Notes

- Corrected from the official docs: the emergency stop table had one row "| **Apply an IAM deny policy, revoke IAM roles, or bind a Principal Access Boundary (Principal Access Boundary) policy** | Blocks the agent identity or attached service account from calling Google Cloud APIs and resources. Evaluated on each API request; doesn't terminate the runtime container itself. | ...", which presents binding a Principal Access Boundary policy as a block of all Google Cloud API calls. The table above splits it into two rows: the IAM deny policy and role revocation row keeps the source's text, and Principal Access Boundary has its own row, because it blocks only access to resources outside the boundary while calls to resources inside it continue under the existing allow policies. The effects differ. Revoking IAM roles or attaching an IAM deny policy removes or blocks the agent's permissions. A Principal Access Boundary policy only restricts which resources a principal is eligible to access (IAM policy types: https://docs.cloud.google.com/iam/docs/policy-types); the agent identity overview says it "limits the resources that an agent can access, regardless of other permissions that the agent has" and that agents subject to it "are only eligible to access the resources specified in those policies". It does not revoke access to resources that stay inside the boundary; those calls are still decided by allow and deny policies. For an emergency stop of Google Cloud API access, revoke the IAM roles or attach an IAM deny policy; use a Principal Access Boundary policy only to cut off resources outside the boundary, and confirm the block in Cloud Logging as in step (3). A Principal Access Boundary policy blocks only the permissions included in its enforcement version (https://docs.cloud.google.com/iam/docs/pab-blocked-permissions), and policies bound to the same principal are additive, so a resource that any of them lists stays eligible (https://docs.cloud.google.com/iam/docs/principal-access-boundary-policies): before relying on one, check which permissions its enforcement version covers and which other Principal Access Boundary policies are bound to the principal. For a cut-off that does not depend on either, remove the allow binding, or deny the permissions with an IAM deny policy, which can deny only the permissions supported in deny policies (https://docs.cloud.google.com/iam/docs/deny-access).
- Dashboard tabs (Console):
  - Overview: Agent latency, request count, error rate.
  - Models: Model calls, model error rate, model token usage.
  - Tools: Tool calls, tool error rate, tool latency.
  - Usage: Token usage by input and output, container CPU and memory allocation.
  - Logs: Agent logs, if Cloud Logging is enabled for the agent.
- Emergency stop steps: (1) halt runtime execution (treat the agent as stopped only after the delete operation is done without `error`, see Wait for the operation; delete the agent with `client.runtimes.delete(name="RESOURCE_NAME", force=True)`, the console, or `reasoningEngines.delete`; with REST, add the query parameter `force=true` (`DELETE https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID?force=true`) when the agent has sessions or memories, because without it the request "will fail with FAILED_PRECONDITION error when the reasoning engine has undeleted child resources" (Discovery `aiplatform.v1`, `reasoningEngines.delete` parameter `force`, location `query`) and the runtime keeps running; `force` deletes those sessions and memories irreversibly), or keep the agent and stop traffic to a faulty revision. These are separate operations:
  - Reroute traffic: update the agent with `trafficSplitManual` to route 100% of root-endpoint traffic to a known-good revision. This changes only traffic sent to the root agent endpoint; direct requests to a specific active revision resource path continue.
  - Stop direct calls to a specific revision: delete that revision (`client.runtimes.revisions.delete(name=".../reasoningEngines/RESOURCE_ID/runtimeRevisions/REVISION_ID")` with `api_version` `v1beta1`, or the REST method the source calls `reasoningEngineRuntimeRevisions.delete`: `DELETE https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID/runtimeRevisions/REVISION_ID`, present only in the `aiplatform.v1beta1` Discovery document). Only revisions that are not configured to receive traffic can be deleted, so reroute traffic first. Deleted revisions cannot be restored. The manage-revisions page (sections "Manual deletion" and "Agent Gateway and revisions") documents no separate operation that archives one chosen revision.
  - Updating `spec.deployment_spec.agent_gateway_config` is a change of the agent's Agent Gateway binding, not a revision-archive operation. As a side effect, attaching, changing or detaching the binding creates a new revision and irreversibly archives every revision that existed before the change; it is rejected with `FAILED_PRECONDITION` while any manual traffic split is set. The emergency-stop table above and the source's "Traffic rollback without deleting the agent" step present it as a way to archive pre-existing revisions; use it for that only if changing the gateway association is intended.
- Emergency stop steps, continued: (2) revoke downstream access with a `DENY` rule for the agent's `principal://` or `principalSet://` identifier in the UAP bound to the gateway (check that the IAP authorization extension is in enforcement mode: `iamEnforcementMode` removed from its metadata, not `"DRY_RUN"`), or revoke the IAM roles of the agent identity or its service account / attach an IAM deny policy to block its Google Cloud API calls (only under the conditions in the next bullet, and only once the block is confirmed); a Principal Access Boundary policy only blocks access to resources outside the boundary, and calls to resources inside it are still allowed by the existing allow policies (see the first bullet of these Notes); it also blocks only the permissions in its enforcement version, and a resource listed by another Principal Access Boundary policy bound to the principal stays eligible, so it is not a full stop on its own; (3) policy changes take 2 to 7 minutes (longer for `principalSet` updates), so pair policy revocation with runtime deletion or traffic rerouting, then confirm in Cloud Logging by querying `is_agentic=true` and `networkservices.googleapis.com/gateway_requests` denials.
- Before you rely on an IAM deny policy or role revocation (not in the official docs): a deny rule applies only to the principals and permissions it names, and revoking one role does not help while the same permission is still granted through inheritance from a parent resource or through a group. Identify the permissions of the APIs to stop, check the runtime identity's effective grants (for a service account, `gcloud policy-intelligence troubleshoot-policy iam RESOURCE --principal-email=EMAIL --permission=PERMISSION`, which "Uses a resource's effective IAM allow policy and IAM deny policy" in the gcloud 593.0.0 help, or `gcloud asset analyze-iam-policy` with `--identity` and `--expand-groups`), and afterwards confirm that a call needing that permission is denied. The help shows only email principals for the troubleshooter (`--principal-email`: "Only Google Accounts and service accounts are supported."); whether either command accepts the agent identity's `principal://` identifier is not confirmed in the official docs, so for agent identity verify by making the call as the agent and checking that it fails with a permission error (`PERMISSION_DENIED`, `reason: IAM_PERMISSION_DENIED`; https://docs.cloud.google.com/iam/docs/permission-error-messages). A deny rule also does not apply to its `exceptionPrincipals` or to its `exceptionPermissions` (https://docs.cloud.google.com/iam/docs/deny-overview), and a policy change is not in effect until it has propagated (the table's propagation column). Until the denial is confirmed, do not treat the agent as cut off; deleting the runtime, with the delete operation done without `error` (Wait for the operation), remains the definitive stop.
- Deleting an agent invalidates its agent identity; any UAP that grants permissions to that principal keeps the defunct principal in its rules and the policy binding stays active. Update the UAP to remove the principal, and delete the binding if no active principals remain.
- Corrected from the official docs: both Python delete examples passed `force=True, # Optional, if the agent has resources (e.g. sessions, memory)`, which deletes the agent's sessions and memories along with it; the examples omit it and the forced variant is described in the sentence before them.
- Irreversible: deleting a deployed agent terminates its instances and invalidates its identity. `force=True` deletes child resources (for example sessions and memory); without it the request fails with `FAILED_PRECONDITION` when child resources exist (Discovery document `aiplatform.v1`, `reasoningEngines.delete` query parameter `force`; the source's `curl -X DELETE` example has no `force` parameter). Try deletes in a disposable project first.
- Telemetry (Console): after enabling traces during development, use the **Telemetry configuration** column to toggle OpenTelemetry traces and logs, logging of prompt inputs and response outputs, container scaling / resources / concurrency (recommended `2 * CPU + 1`, default `9`), and Memory Bank Generation / Retrieval / Retention settings (editing requires `aiplatform.reasoningEngines.update`). If telemetry collection is disabled, redeploy and update the Vertex AI SDK to `>= 1.126.1` to see the Observability options.
- Successful list / get / patch / delete calls return a 2xx status.
- Corrected from the official docs: the PATCH URL was `"https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID?update_mask="display_name,description""`; the shell joins the adjacent quoted and unquoted parts into `...?update_mask=display_name,description`. The Discovery document (`aiplatform.v1`, `reasoningEngines.patch`) names the query parameter `updateMask` (a `google-fieldmask`), so the example uses `updateMask=displayName,description`.
- Corrected from the official docs: the update example passed `agent=UPDATED_AGENT` with a `config` that had no `staging_bucket`. In google-cloud-agentplatform 2.10.0 (`agentplatform/_genai/runtimes.py`), `update` documents "ValueError: If `config.staging_bucket` was not set when `runtime` is specified.", and with an agent object `_set_package_spec` calls `_validate_staging_bucket_or_raise`, which raises "Please provide a `staging_bucket` in `client.runtimes.create(...)`." (`_runtimes_utils.py`). `STAGING_BUCKET` is a variable holding a `gs://BUCKET_NAME` URI.
- The Python `update` / `delete` templates use `RESOURCE_NAME`, `UPDATED_AGENT`, `REQUIREMENTS` and `EXTRA_PACKAGES` as variables for your own values (for example `RESOURCE_NAME = "projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID"`).
- The source also shows Console steps and PowerShell variants.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-revisions-and-traffic (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the update `config` had no `gcs_dir_name`; the `GCS_DIR_NAME` placeholder was added.
- Corrected from the official docs: the emergency-stop table and step (2) give `iamEnforcementMode: "ENFORCE"`; the IAM policy guide (iam-overview-uap.md) says to enforce by removing `iamEnforcementMode` from the authorization extension metadata (the console writes `iamEnforcementMode: "ENFORCED"` when creating a gateway). `"ENFORCE"` is the value the governance guide gives for `sgpEnforcementMode`. The table cell about `agent_gateway_config` adds the archive side effect described in the Notes below.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-deployed-agents (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: both list examples used `print(agent)` and the REST list returned full resources. In google-cloud-agentplatform 2.10.0, `client.runtimes.list()` yields `types.Runtime`, whose `api_resource` is a `ReasoningEngine` with `name`, `display_name` and `spec` (`agentplatform/_genai/types/common.py`).
- Adapted from the official docs: the REST get example returned the whole `ReasoningEngine`, including `spec` (deployment settings such as environment variables). `fields` is a top-level parameter of the `aiplatform.v1` Discovery document ("Selector specifying which fields to include in a partial response"), so it applies to `reasoningEngines.get` as well; request other fields only when you need them, and do not log a full response.
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body`.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell.

- Long-running operations (not in the official docs): in the `aiplatform.v1` Discovery document, `reasoningEngines.create`, `reasoningEngines.patch` and `reasoningEngines.delete` return `GoogleLongrunningOperation`, and `projects.locations.reasoningEngines.operations.get` is `GET v1/{+name}` (flat path `v1/projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/operations/{operationsId}`), also returning `GoogleLongrunningOperation`; its `done` field: "If the value is `false`, it means the operation is still in progress. If `true`, the operation is completed, and either `error` or `response` is available." In google-cloud-agentplatform 2.10.0 (`agentplatform/_genai/runtimes.py`), `create` and `update` call `_runtimes_utils._await_operation`, which loops `while not operation.done`; `delete` logs "Started Runtime delete operation" and returns the `DeleteRuntimeOperation` (fields `name`, `done`, `error`) without waiting, and the agent object's `delete` (`types/common.py`) returns `None`.
- Adapted from the official docs: both Python delete examples save the operation that `client.runtimes.delete` returns and print its `name`. In google-cloud-agentplatform 2.10.0, `Runtimes.delete(*, name, force, config)` (`agentplatform/_genai/runtimes.py`) returns `types.DeleteRuntimeOperation` (fields `name`, `metadata`, `done`, `error`) without waiting, and the agent object's `delete` (`agentplatform/_genai/types/common.py`) calls `self.api_client.delete(name=self.api_resource.name, ...)` and returns `None`.
- Adapted from the official docs: the PATCH, DELETE and operation polling requests add `fields=name,done,error`. The system parameters page lists `$fields` / `fields` as the "`FieldMask` used for response filtering" (https://cloud.google.com/apis/docs/system-parameters), and `fields` is a top-level parameter of the `aiplatform.v1` Discovery document. A finished `reasoningEngines.patch` operation has the `ReasoningEngine` in `response` ("The normal, successful response of the operation."), which includes `spec`.
## Related

- [deploy-an-agent.md](./deploy-an-agent.md)
- [use-an-agent.md](./use-an-agent.md)
- [runtime-contract.md](./runtime-contract.md)
