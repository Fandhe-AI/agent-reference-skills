---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions/manage-with-api
---

# Manage sessions with API calls

How to list, create, get and delete sessions, and list and append session events, with the Agent Platform SDK (module `agentplatform` from the `google-cloud-agentplatform` package) or direct REST calls, when you do not want an ADK agent to manage sessions. Sessions need a parent Agent Runtime instance; no code deployment is required.

## Signature / Usage

### Create an Agent Runtime instance

Requires ADC (gcp-auth.md in overview-setup-sdk). The examples on this page work only on the instance created here (not in the official docs).

Adapted (not in the official docs): the created instance's name is saved in `created_runtime_name`, which Clean up checks, and `ALLOWED_RUNTIME_NAME` is set for Get a session (in a server, the Runtime name your server chose). These, `remote_agent` and the session names `created_session_name` and `ttl_session_name` are first reset to `None`, before the client is created, so a rerun that fails keeps no name from an earlier run; run Clean up before running this again (Notes).

```python
import agentplatform

remote_agent = created_runtime_name = ALLOWED_RUNTIME_NAME = None
created_session_name = ttl_session_name = None
client = agentplatform.Client(
  project="PROJECT_ID",
  location="LOCATION"
)
# If you don't have an Agent Runtime instance already, create an instance.
remote_agent = client.runtimes.create()
created_runtime_name = remote_agent.api_resource.name
ALLOWED_RUNTIME_NAME = remote_agent.api_resource.name

# Optionally, print out the Agent Runtime resource name. You will need the
# resource name to interact with Sessions later on.
print(remote_agent.api_resource.name)
```

### List sessions

Not in the official docs: without a filter, the list returns every session in the runtime, so that form is for an administrator only. A shared backend lists only the caller's sessions with the filtered form below.

Adapted (not in the official docs): `print(session)` is written as `print(session.name)`, so no session state is printed (Notes).

```python
for session in client.sessions.list(
    name=remote_agent.api_resource.name,  # Required
):
    print(session.name)
```

Adapted (not in the official docs): the filter `"user_id=USER_ID"` sent `USER_ID` as text; it is built from the `USER_ID` variable in the quoted form of the Discovery example `user_id="123"`, and an ID with `"` or `\` is rejected (Notes). `USER_ID` is set from `AUTHENTICATED_USER_ID` (an internal ID assigned to exactly one authenticated principal and never reused (e.g. a user-table primary key), looked up from the verified token, never request input; store, compare and build `SCOPE` with it), and an empty ID stops the example before the list call. `print(session)` is written as `print(session.name)` (Notes).

```python
# To list sessions for a specific user:
USER_ID = AUTHENTICATED_USER_ID
if not USER_ID:
    raise PermissionError("no authenticated user")
if '"' in USER_ID or "\\" in USER_ID:
    raise ValueError("USER_ID must not contain a double quote or backslash")
for session in client.sessions.list(
    name=remote_agent.api_resource.name,  # Required
    config={"filter": f'user_id="{USER_ID}"'},
):
    print(session.name)
```

The REST examples on this page keep the source's host `LOCATION-aiplatform.googleapis.com`, which is right only for a region. When `LOCATION` is `global`, `us` or `eu`, replace that host in each URL with `aiplatform.googleapis.com`, `aiplatform.us.rep.googleapis.com` or `aiplatform.eu.rep.googleapis.com` respectively, and keep the path, `LOCATION` in it included (Notes).

REST request (API version `v1beta1`):

```text
GET https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID/sessions
```

Not in the official docs: this REST list has no filter and returns the first page of up to 100 sessions, other users' included (`sessions.list` `pageSize`, Discovery `aiplatform.v1beta1`), so it is for an administrator only; a shared backend takes `USER_ID` from `AUTHENTICATED_USER_ID`, stops on an empty ID or one containing `"` or `\`, as the Python example does, then URL-encodes the whole expression `user_id="USER_ID"` as `filter` (Options).

Adapted (not in the official docs): added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments and trace; `TOKEN` is not exported to `curl` (Notes).

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --globoff --fail-with-body -X GET \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID/sessions" )
```

### Create a session

Adapted (not in the official docs): the source's `session_id=SESSION_ID` is removed, so the service generates the session ID (Notes). `session` and `created_session_name` are first reset to `None`; the created session's name is kept in `created_session_name` for Get a session (Notes). `USER_ID` is first set from `AUTHENTICATED_USER_ID`, and an empty ID stops the example.

```python
session = created_session_name = None
USER_ID = AUTHENTICATED_USER_ID
if not USER_ID:
    raise PermissionError("no authenticated user")
session = client.sessions.create(
    name=remote_agent.api_resource.name,  # Required
    user_id=USER_ID, # Required
)
created_session_name = session.response.name
```

Not in the official docs: the example lets the service generate the session ID ("If not provided, Vertex AI will generate a value for this ID.", Discovery, Notes). Pass a custom ID, as `config={"session_id": SESSION_ID}` (the SDK takes it in its config), only if you can guarantee that no ID is reused in the same Runtime: a custom ID can be reused after its session is deleted (also when its TTL expires), and the ownership check in Get a session is only as strong as that (Notes).

Not in the official docs: the REST create, like the other REST examples on this page, is for an administrator or a single CLI run; a shared backend uses the Python example, which keeps `AUTHENTICATED_USER_ID` in the request and builds the request from it.

REST request:

```text
POST https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID/sessions
```

Adapted (not in the official docs): `USER_ID` is quoted, as in the command below, because `Session.userId` is a string (Notes).

```text
{
  "userId": "USER_ID"
}
```

Run the following command:

Adapted (not in the official docs): added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments and trace; `TOKEN` is not exported to `curl` (Notes). The body is sent on standard input instead of through `request.json`, and `USER_ID` is quoted because `Session.userId` is a string (Notes). The body goes to `curl` on standard input from a quoted here-document, so no value in it is read by the shell: write each value as the content of a JSON string (`\"` for `"`, `\\` for `\`); a line holding only `EOF` cannot be part of it.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --globoff --fail-with-body -X POST \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     -H "Content-Type: application/json; charset=utf-8" \
     --data-binary @- \
     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID/sessions" <<'EOF' )
{"userId": "USER_ID"}
EOF
```

The response is a long-running operation that you can query to check the creation status of the session. Not in the official docs: stop on its `error`; when it is done, the last segment of `response.name` is the `SESSION_ID` of the get and delete requests.

### Configure session time to live (TTL)

Set a time to live; the server calculates the expiration as `create_time + ttl` for new sessions or `update_time + ttl` for updated sessions.

Adapted (not in the official docs): `USER_ID` is first set from `AUTHENTICATED_USER_ID`, and an empty ID stops the example (Notes). The created session's name is kept in `ttl_session_name`, reset to `None` first.

```python
USER_ID = AUTHENTICATED_USER_ID
if not USER_ID:
    raise PermissionError("no authenticated user")
ttl_session_name = None
ttl_operation = client.sessions.create(
    name=remote_agent.api_resource.name,  # Required
    user_id=USER_ID, # Required
    config={
        # Session will be deleted 10 days after creation time.
        "ttl": f"{24 * 60 * 60 * 10}s"
    }
)
ttl_session_name = ttl_operation.response.name
```

### Get a session

Not in the official docs: `client.sessions.get` takes no `user_id` (Adapted note below), so the example checks the returned session itself. Grant the `aiplatform.sessions.*` permissions only to that backend's service identity, not to end users, so that every call goes through this check. The check and the get, append or delete after it are separate requests, so on a shared backend use these examples only where no session ID can be reused for another user in between (Create a session); otherwise give each user a separate Runtime.

Adapted (not in the official docs): removed `user_id=USER_ID, # Required`, because `client.sessions.get` in google-cloud-agentplatform 2.10.0 takes only `name` and `config` (keyword-only), so an extra `user_id` keyword raises `TypeError`. `owned_session` takes only a session ID, stops with `PermissionError` unless the whole ID matches the pattern (Notes), builds the name under `ALLOWED_RUNTIME_NAME`, the Runtime name your server chose, then requires the session's `user_id` to equal `AUTHENTICATED_USER_ID`, the user ID your server took from the caller's authentication (never from request input), else raises `PermissionError`; each example below calls it first. `REQUESTED_SESSION_ID` (in a server, the ID from the request) is the last segment of `created_session_name` from Create a session (Notes); the example stops if `created_session_name` is not set.

```python
import re


def owned_session(session_id):
    if not ALLOWED_RUNTIME_NAME or not isinstance(session_id, str) or not re.fullmatch("[a-z0-9]([a-z0-9-]{0,61}[a-z0-9])?", session_id):
        raise PermissionError("not a session ID")
    s = client.sessions.get(
        name=f"{ALLOWED_RUNTIME_NAME}/sessions/{session_id}",  # Required
    )
    if not AUTHENTICATED_USER_ID or s.user_id != AUTHENTICATED_USER_ID:
        raise PermissionError("the session does not belong to the caller")
    return s

if not created_session_name:
    raise SystemExit("no session name: check the result of Create a session")
REQUESTED_SESSION_ID = created_session_name.rpartition("/")[2]
session = owned_session(REQUESTED_SESSION_ID)
# session.name will correspond to
#   'projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID/sessions/SESSION_ID'
```

Not in the official docs: the REST examples do not check ownership and are for an administrator; a shared backend must first make the Python example's Runtime and `userId` checks before listing events or deleting.

REST:

Adapted (not in the official docs): added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments and trace; `TOKEN` is not exported to `curl` (Notes).

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --globoff --fail-with-body -X GET \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID/sessions/SESSION_ID" )
```

### List events in a session

Adapted (not in the official docs): the block calls `owned_session` (Get a session) and uses `session.name` (Notes); `print(session_event)` is written as `print(session_event.name)`, so no event content is printed.

```python
session = owned_session(REQUESTED_SESSION_ID)
for session_event in client.sessions.events.list(
    name=session.name,
):
    print(session_event.name)
```

Adapted (not in the official docs): added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments and trace; `TOKEN` is not exported to `curl` (Notes).

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --globoff --fail-with-body -X GET \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID/sessions/SESSION_ID/events" )
```

### Append an event to a session

Adapted (not in the official docs): the block calls `owned_session` (Get a session) and uses `session.name` (Notes).

```python
import datetime

session = owned_session(REQUESTED_SESSION_ID)
client.sessions.events.append(
    name=session.name,
    author="user",                                              # Required.
    invocation_id="1",                                          # Required.
    timestamp=datetime.datetime.now(tz=datetime.timezone.utc),  # Required.
    config={
        "content": {
            "role": "user",
            "parts": [{"text": "hello"}]
        },
    },
)
```

The `config` field `raw_event` can carry arbitrary data in session events, for interoperability with other agent frameworks or for custom event data (the source shows `{"content": "hello", "custom_field": "custom_value"}`).

### Delete a session

Adapted (not in the official docs): the returned operation is saved and its `name` printed, and the block calls `owned_session` (Get a session) and uses `session.name` (Notes).

```python
session = owned_session(REQUESTED_SESSION_ID)
operation = client.sessions.delete(name=session.name)
print(operation.name)
```

Not in the official docs: treat the session as deleted only when that operation is done without `error` (not with the `v1` request of Wait for the operation on manage-deployed-agents.md in agent-runtime-deploy-manage), polling `operation.name` with `operations.get` on `v1beta1`, the API version google-cloud-agentplatform 2.10.0 sends on (see the polling request in api-quickstart.md; `GET v1beta1/{+name}` in Discovery `aiplatform.v1beta1`), on the same host the delete went to: the host for `LOCATION` given above, not always `LOCATION-aiplatform.googleapis.com`. If `GOOGLE_GENAI_API_VERSION` is set, replace `v1beta1` in the URL with its value.

Adapted (not in the official docs): added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments and trace; `TOKEN` is not exported to `curl` (Notes).

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --globoff --fail-with-body -X DELETE \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID/sessions/SESSION_ID" )
```

Not in the official docs: the response is a long-running `Operation` (Discovery `aiplatform.v1beta1`, Notes). Take its `name` (`.../operations/OPERATION_ID`) and poll `GET https://LOCATION-aiplatform.googleapis.com/v1beta1/OPERATION_NAME` (`operations.get`), on the host the DELETE went to (for `global`, `us` or `eu`, the host given above), until `done` is `true`; the session is deleted only if the operation has no `error`. The source states: "You should receive a successful status code (2xx) and an empty response." (Source inconsistency, Notes)

### Clean up

This deletes the Agent Runtime instance created in Create an Agent Runtime instance. It passes `force=True`, which also deletes the child resources (sessions and memories) of the instance; this cannot be undone.

Adapted (not in the official docs): the source's `remote_agent.delete(force=True)` deletes whatever instance `remote_agent` holds and returns `None`; this deletes only `created_runtime_name`, if it is set, and prints the delete operation's `name` (Notes).

```python
if created_runtime_name:
    operation = client.runtimes.delete(name=created_runtime_name, force=True)
    print(operation.name)
```

Not in the official docs: treat the instance as deleted only when that operation is done without `error` (not with the `v1` request of Wait for the operation on manage-deployed-agents.md in agent-runtime-deploy-manage), polling `operation.name` with `operations.get` on `v1beta1`, the API version google-cloud-agentplatform 2.10.0 sends on (see the polling request in api-quickstart.md; `GET v1beta1/{+name}` in Discovery `aiplatform.v1beta1`), on the same host the delete went to: the host for `LOCATION` given above, not always `LOCATION-aiplatform.googleapis.com`. If `GOOGLE_GENAI_API_VERSION` is set, replace `v1beta1` in the URL with its value.

## Options / Props

| Name | Type | Default | Description |
|---|---|---|---|
| `filter` | — | — | List sessions: Python `config={"filter": f'user_id="{USER_ID}"'}` (from the `USER_ID` variable; see the notes); REST query parameter `filter` with the value `user_id="USER_ID"`, URL-encoded as `?filter=user_id%3D%22USER_ID%22`: validate `USER_ID` as in the Python example, then URL-encode the whole expression (the source writes `user_id=\"USER_ID\"`, with JSON escaping). |
| `orderBy` | — | `create_time desc` | List sessions (REST): `create_time`, `update_time` or `display_name`; append `%20desc` for descending, for example `?orderBy=create_time%20desc`. |
| `ttl` / `expire_time` | — | TTL of 365 days | Session expiration. All sessions must have one; the session and its child events are deleted automatically after it elapses. If neither is specified, the system applies the default TTL. |
| `author`, `invocation_id`, `timestamp` | — | — | Required when appending an event. |

## Notes

- `LOCATION`: Your region; see the supported regions for Sessions at https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations. Sessions supports regional, multi-regional (`us` and `eu`) and global (`global`) endpoints.
- `USER_ID`: Your own user ID, with a character limit of 128 (for example `user-123`).
- `SESSION_ID`: Optional custom session ID. If the first character is a letter, up to 63 characters of `[a-z0-9-]`, and the last character must be a letter or number. If the first character is a number, up to 9 characters of `[0-9]` with no leading zeros. These rules prevent collisions with system-generated IDs.
- Not in the official docs: Discovery `aiplatform.v1beta1` `sessions.create` `sessionId`: "Optional. The user defined ID to use for session, which will become the final component of the session resource name. If not provided, Vertex AI will generate a value for this ID." ... "An ID made up only of digits cannot be reused by a new session until the original session has been permanently deleted, which happens some time after you delete it. An ID containing a letter becomes available again as soon as the session is deleted." It does not say whether a generated ID is ever reused.
- Not in the official docs: the REST examples send the token of whatever credential gcloud resolves, not Application Default Credentials: the active account (`core/account`) unless `CLOUDSDK_AUTH_ACCESS_TOKEN`, `auth/access_token_file`, `auth/credential_file_override` (a hidden property, not in the help) or `auth/impersonate_service_account` overrides it (gcloud 593.0.0 `core/credentials/store.py`), and the token subshell unsets none of these. Before running, check without printing a token: `gcloud config get` for `core/account` and those three `auth/` properties, and whether `CLOUDSDK_AUTH_ACCESS_TOKEN`, `CLOUDSDK_AUTH_ACCESS_TOKEN_FILE`, `CLOUDSDK_AUTH_CREDENTIAL_FILE_OVERRIDE` and `CLOUDSDK_AUTH_IMPERSONATE_SERVICE_ACCOUNT` are set (for example `[ -n "${CLOUDSDK_AUTH_ACCESS_TOKEN+x}" ]`). That principal needs the required permissions on the project; the gcloud authorization pages (config-auth) of the gcp-cli skill cover these settings.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions/manage-with-api (retrieved 2026-11-21; required roles rechecked 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- By default `client.sessions.list` and the REST list return sessions sorted by `create_time desc`, which keeps pagination stable when active sessions update concurrently. The Python SDK does not expose an `order_by` option; use the REST API to sort by another field.
- Corrected from the official docs: the get-session example passed `user_id=USER_ID, # Required` to `client.sessions.get`.
- Adapted from the official docs: the get-session example raises `PermissionError` unless the fetched session's `user_id` (`Session.userId`, "Required. Immutable. String id provided by the user", Discovery `aiplatform.v1beta1`) equals a non-empty `AUTHENTICATED_USER_ID`, and takes only an ID, never a name, from the request, as in [generate-memories.md](./generate-memories.md). Not in the official docs: the pattern is Discovery's rule for a custom `sessionId` ("This value may be up to 63 characters, and valid characters are `[a-z0-9-]`. The first and last characters must be a letter or number.", `aiplatform.v1beta1`); the format of a generated ID is not documented, so one outside the pattern is rejected. The list, append and delete examples each call it first. In a server, keep `USER_ID`, `REQUESTED_SESSION_ID` and `created_session_name` request-local, never in module or global state. The REST examples do not check it.
- Corrected from the official docs: the create-session example passed `session_id=SESSION_ID,` as a keyword argument of `client.sessions.create`, which in google-cloud-agentplatform 2.10.0 takes only `name`, `user_id` and `config`; `session_id` is a field of its config (`CreateRuntimeSessionConfig`). The example leaves it out, so the service generates the ID (Discovery, above).
- Adapted from the official docs: `client.sessions.create` returns an operation (`RuntimeSessionOperation` in google-cloud-agentplatform 2.10.0); with the default `wait_for_completion` it waits, raises `RuntimeError` on an `error` or a missing `response` (`sessions.py`), and sets `response` to the created session, so the example needs no check of its own. The create example keeps `session.response.name` (as the Memory Bank quickstart reads it) in `created_session_name`, and the get example uses its last segment as the ID. Later examples on this page reassign `session` from `client.sessions.get`, which returns the session itself.
- The REST samples use API version `v1beta1`.
- Adapted from the official docs: the list, create and TTL examples set `USER_ID = AUTHENTICATED_USER_ID` and stop on an empty ID, so creating a session does not depend on the list example. In a custom-ID `config`, `SESSION_ID` is a variable name, as in the source; assign your own value to it first, or write it as a string.
- Not in the official docs: the create-instance example sets `remote_agent`, `created_runtime_name` and `ALLOWED_RUNTIME_NAME` (with `created_session_name` and `ttl_session_name`, before the client is created), and the create-session example `session` and `created_session_name`, to `None` first, and each name only from that run's result. If `agentplatform.Client(...)` or `runtimes.create()` raises, Clean up deletes nothing; if `sessions.create()` raises, it still deletes the new instance; Get a session stops in both cases. A rerun also drops the earlier run's names, so Clean up no longer deletes the earlier instance: run Clean up before creating the instance again.
- Adapted from the official docs: the source's list filter `"user_id=USER_ID"` sends `USER_ID` as text; the example builds `user_id="..."` from the variable, as in the Discovery example `user_id="123"` (`sessions.list` `filter`), and rejects an ID containing `"` or `\`, because the docs do not say how to escape them.
- CMEK cannot be used with the `global` endpoint, and CMEK instances that also deploy an agent support single-region locations only. Protect session traffic with VPC Service Controls; see [sessions.md](./sessions.md).
- Corrected from the official docs: the clean-up called `remote_agent.delete(force=True)`, which deletes the instance in `remote_agent` (an existing one too) with all its sessions and memories, and returns `None` without waiting (google-cloud-agentplatform 2.10.0, `types/common.py`). The example deletes only `created_runtime_name`, if it is set, with `client.runtimes.delete`, which returns `DeleteRuntimeOperation` (`name`, `metadata`, `done`, `error`) without waiting (`runtimes.py`). Try the delete calls in a disposable project first.
- Adapted from the official docs: the source discards the result of `client.sessions.delete`, which returns `DeleteRuntimeSessionOperation` (`name`, `metadata`, `done`, `error`) without waiting (google-cloud-agentplatform 2.10.0, `sessions.py`). Source inconsistency: the source says the REST delete returns an empty response, but in Discovery `aiplatform.v1beta1` (revision 20261124, the version the example calls) `sessions.delete` (`DELETE v1beta1/{+name}`) returns `GoogleLongrunningOperation`, as it does in `aiplatform.v1`; `operations.get` is `GET v1beta1/{+name}` for the `reasoningEngines/.../sessions/.../operations` and `reasoningEngines/.../operations` names.
- The source puts Delete a session before List events and Append an event; it is moved after them here so that, run top to bottom, the event examples use a session that still exists. In that run Get a session fetches `created_session_name`, and its checks pass, because `ALLOWED_RUNTIME_NAME` is that Runtime's name and Create a session sets `USER_ID` from `AUTHENTICATED_USER_ID`.
- The source's REST "Append an event" section repeats the create-session request (`POST .../sessions` with `{"userId": USER_ID}`) rather than an `events:append` request, so no REST append example is kept here. The Console and PowerShell forms, and the absolute-time `expire_time` Python example, are also omitted.
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body` or `--globoff` (no `{}[]` globbing).
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell. Logging settings are not from the docs.
- Adapted from the official docs: the source sends `{"userId": USER_ID}` with `-d @request.json`; the example sends the body on standard input from a quoted here-document and quotes `USER_ID` in it and in the request body shown before it, because `Session.userId` is a string (Discovery `aiplatform.v1beta1`).
- The REST examples keep the source's region host `LOCATION-aiplatform.googleapis.com`; `global` uses `aiplatform.googleapis.com` and `us` / `eu` use `aiplatform.us.rep.googleapis.com` / `aiplatform.eu.rep.googleapis.com` (https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations, retrieved 2026-11-24).
- Adapted from the official docs: the source prints whole `Session` and `SessionEvent` objects, which hold `session_state` and the event `content` and `raw_event` (google-cloud-agentplatform 2.10.0 `types/common.py`); the examples print only their `name`.
- Required roles (retrieved 2026-12-24): `roles/aiplatform.user` to create, view or delete an Agent Runtime instance, and `roles/aiplatform.sessionUser` to create and manage sessions and events. For narrower access, `sessionViewer` only gets and lists sessions and lists events, and `sessionEditor` only creates, updates and deletes sessions and appends events (no get or list). `roles/aiplatform.user` "doesn't include permissions to access sessions or session events" (access-control.md in security-iam-vpc-sc-cmek).

## Related

- [sessions.md](./sessions.md)
- [memory-bank.md](./memory-bank.md)
- [api-quickstart.md](./api-quickstart.md)
