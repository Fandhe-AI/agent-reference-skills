---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/api-quickstart
---

# Memory Bank API quickstart

Use the Agent Platform SDK (`agentplatform`) to call Memory Bank directly: generate memories from Sessions events, upload memories, retrieve them and remove them. Use this path if you do not want an agent framework to orchestrate the calls, or you use a framework other than the Agent Development Kit (ADK). Complete "Set up for Memory Bank" (https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup) first.

## Signature / Usage

### Create a Memory Bank instance and a Sessions instance

Requires ADC (gcp-auth.md in overview-setup-sdk). To use an existing instance, put `sessions = client.runtimes.get(name="projects/PROJECT_ID/locations/LOCATION/reasoningEngines/REASONING_ENGINE_ID")` and `created_runtime_name = None` in place of the `client.runtimes.create()` and `created_runtime_name = sessions.api_resource.name` lines (not in the official docs; `Runtimes.get(*, name, config)` returns a `Runtime` in google-cloud-agentplatform 2.10.0).

Adapted (not in the official docs): the created instances' names are saved in `created_memory_bank_name` and `created_runtime_name`, which Clean up checks. These, `created_session_name`, `memory_bank` and `sessions` are first reset to `None`, before the client is created, so a rerun that fails keeps no names from an earlier run; run Clean up before running this again, also after a failure (Notes).

```python
import agentplatform

memory_bank = sessions = created_memory_bank_name = created_runtime_name = created_session_name = None
client = agentplatform.Client(
  project="PROJECT_ID",
  location="LOCATION"
)

memory_bank = client.memory_banks.create()
created_memory_bank_name = memory_bank.name
sessions = client.runtimes.create()
created_runtime_name = sessions.api_resource.name
```

### Create a session and append events

Memories generated from the session are keyed by the scope `{"user_id": "USER_ID"}` unless you provide a scope when generating. In a shared service, set `user_id` and `scope` on the server from the authenticated caller's key (an internal ID assigned to exactly one authenticated principal and never reused (e.g. a user-table primary key), looked up from the verified token), not from client input (not in the official docs).

Adapted (not in the official docs): the comment's `sessions.name` is written as `sessions.api_resource.name`, the resource name of the `Runtime` that `client.runtimes.create()` returns in google-cloud-agentplatform 2.10.0 (Notes). `USER_ID` and `SCOPE = {"user_id": USER_ID}` are defined first, and the session is created with `user_id=USER_ID`, so the later examples use the same scope (Notes). `name` is `sessions.api_resource.name`, the instance created (or got) above (Notes). `session` and `created_session_name` are first reset to `None`, and the later examples use `created_session_name` (Notes).

```python
USER_ID = "USER_ID"
SCOPE = {"user_id": USER_ID}

session = created_session_name = None
session = client.sessions.create(
  # The name can be fetched using `sessions.api_resource.name`.
  name=sessions.api_resource.name,
  user_id=USER_ID
)
created_session_name = session.response.name
```

Adapted (not in the official docs): `session.response.name` is written as `created_session_name` (Notes).

```python
import datetime

client.sessions.events.append(
  name=created_session_name,
  author="user",  # Required by Sessions.
  invocation_id="1",  # Required by Sessions.
  timestamp=datetime.datetime.now(tz=datetime.timezone.utc),  # Required by Sessions.
  config={
    "content": {
      "role": "user",
      "parts": [{"text": "hello"}]
    }
  }
)
```

### Generate memories from the session

Caution (not in the official docs): the session was created above for `USER_ID`. In a shared service, build `SCOPE` on the server from the authenticated caller (here `{"user_id": USER_ID}`), and if a session ID comes from a request, check it and the session's `user_id` as in [generate-memories.md](./generate-memories.md).

Adapted (not in the official docs): `session.response.name` is written as `created_session_name` (Notes). The returned operation's `error` is checked (Notes).

```python
operation = client.memory_banks.memories.generate(
  name=memory_bank.name,
  vertex_session_source={
    # `session` should have the format "projects/.../locations/.../reasoningEngines/.../sessions/...".
    "session": created_session_name
  },
  # Optional when using Sessions. Defaults to {"user_id": session.user_id}.
  scope=SCOPE
)
if operation.error:
    raise SystemExit(f"memory generation failed: {operation.error}")
```

### Upload memories

Provide pre-extracted facts to consolidate with existing memories:

Adapted (not in the official docs): the returned operation's `error` is checked (Notes).

```python
operation = client.memory_banks.memories.generate(
    name=memory_bank.name,
    direct_memories_source={"direct_memories": [{"fact": "FACT"}]},
    scope=SCOPE
)
if operation.error:
    raise SystemExit(f"memory generation failed: {operation.error}")
```

Or write a memory directly with `CreateMemory` (no extraction or consolidation):

Adapted (not in the official docs): `scope={"user_id": "123"}` is replaced with `SCOPE`, the scope of the other examples (Notes).

```python
memory = client.memory_banks.memories.create(
    name=memory_bank.name,
    fact="This is a fact.",
    scope=SCOPE
)
```

### Retrieve memories

Adapted (not in the official docs): `scope={"user_id": "123"}` and its comment are replaced with `SCOPE`, so retrieval uses the scope the memories were generated with (Notes).

```python
# Retrieve memories for SCOPE.
retrieved_memories = client.memory_banks.memories.retrieve(
    name=memory_bank.name,
    scope=SCOPE
).page
```

### Remove memories

By resource name:

Adapted (not in the official docs): removed `config={"wait_for_completion": True}` (and its comment), because in google-cloud-agentplatform 2.10.0 the config of `memories.delete` (`DeleteMemoryConfig`) has only `http_options` and the SDK models reject unknown fields. The source's `MEMORY_NAME` is replaced by `REQUESTED_MEMORY_ID`, only the memory ID (the last segment of the memory name): the example stops with `PermissionError` unless the whole ID matches the pattern (Notes), builds the name under `memory_bank.name`, and stops unless that memory's `scope` equals `SCOPE`; the same name is fetched and deleted. The returned operation is saved and its `name` printed (Notes).

```python
import re

if not memory_bank.name or not isinstance(REQUESTED_MEMORY_ID, str) or not re.fullmatch("[a-z0-9]([a-z0-9-]{0,61}[a-z0-9])?", REQUESTED_MEMORY_ID):
    raise PermissionError("not a memory ID")
name = f"{memory_bank.name}/memories/{REQUESTED_MEMORY_ID}"
memory = client.memory_banks.memories.get(name=name)
if memory.scope != SCOPE:
    raise PermissionError("the memory is not in this scope")
operation = client.memory_banks.memories.delete(
    name=name,
)
print(operation.name)
```

Not in the official docs: the call returns the operation without waiting; treat the memory as deleted only when that operation is done without `error`. Request the printed `operation.name` as is (`OPERATION_NAME`) with `operations.get` on the API version and host the SDK sent the delete to: `v1beta1` (google-cloud-agentplatform 2.10.0 uses google-genai's default for Agent Platform, `v1beta1` unless `GOOGLE_GENAI_API_VERSION` is set) and `LOCATION-aiplatform.googleapis.com` for a region (for `global`, `us` or `eu`, the hosts on manage-with-api.md). Discovery `aiplatform.v1beta1` has `operations.get` (`GET v1beta1/{+name}`) for both `memoryBanks/*/operations/*` and `memoryBanks/*/memories/*/operations/*` names. Repeat until `done` is true.

Adapted (not in the official docs): this polling request is not in the source. It uses `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`; the token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments and trace, and `TOKEN` is not exported to `curl`, as in the REST examples of manage-with-api.md (Notes). If `GOOGLE_GENAI_API_VERSION` is set, replace `v1beta1` in the URL with its value.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --globoff --fail-with-body -X GET \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     "https://LOCATION-aiplatform.googleapis.com/v1beta1/OPERATION_NAME?fields=name,done,error,response" )
```

Not in the official docs: `memories.delete` takes no condition (Discovery `aiplatform.v1beta1`: only `name`; `DeleteMemoryConfig`: only `http_options`), so a memory deleted and created again under the same name after the `scope` check would be deleted unchecked. Use this example only where the service generates every memory ID (this page passes no `memory_id`) and names are not reused; whether a generated ID can be reused is not documented. Do not use it where callers can choose the ID (`memoryId` of `memories.create`) or in a shared environment where a name can be reused.

By criteria:

Adapted (not in the official docs): this is a dry run (`force=False`) that does not wait and prints how many memories would be purged (if the done operation has a `response`), or the operation name if it is not done yet. The filter always starts with the caller's scope, `scope.user_id="..."` (the form of the source's scope example), joined with `AND` to the value of `FILTER_STRING`, a non-empty condition your server sets (never request input); for a scope-only purge drop the `AND ({FILTER_STRING})` part. `filter_groups` is not passed, because how it combines with `filter` is not documented, so the scope could not be guaranteed. A `SCOPE` other than `{"user_id": ...}`, or a user ID with `"` or `\`, stops the example, and the `wait_for_completion` comment is corrected (Notes).

```python
if set(SCOPE) != {"user_id"} or '"' in SCOPE["user_id"] or "\\" in SCOPE["user_id"]:
    raise ValueError("SCOPE must be {'user_id': ...} without a double quote or backslash")
operation = client.memory_banks.memories.purge(
    name=memory_bank.name,
    filter=f'scope.user_id="{SCOPE["user_id"]}" AND ({FILTER_STRING})',
    # Set to false (default) if you want to stage but not execute the purge operation.
    force=False,
    config={
        # False: purge asynchronously (google-cloud-agentplatform 2.10.0 defaults to True).
        "wait_for_completion": False
    }
)
if operation.error:
    raise RuntimeError(f"purge failed: {operation.error}")
if operation.done:
    if operation.response:
        print(operation.response.purge_count)
else:
    print(operation.name)
```

Not in the official docs: if a name is printed, poll it with `operations.get` (`GET v1beta1/{+name}`, Discovery `aiplatform.v1beta1`; the polling request under Remove memories, whose `fields` includes `response`) until `done`, stop on `error`, and read `response.purgeCount` if there is a `response` (the JSON name of `purge_count`: google-genai models read camelCase aliases, and Discovery has no schema for this response, Notes). If `GOOGLE_GENAI_API_VERSION` is set, replace `v1beta1` in the URL with its value. Do not rerun it with `force=True`: `scope.user_id="..."` also matches memories whose scope has other keys (such as `session_id`), Discovery documents no exact-scope purge filter, and the dry run does not fix the set (with `force` false the request "will be validated but not executed", Discovery `aiplatform.v1beta1`), so a forced purge can irreversibly delete other scopes' memories and ones generated after the dry run. To delete, iterate `client.memory_banks.memories.list` over all pages (`filter` supports `scope` "as a JSON string with equality match only" and `topics`), keep the IDs (the last segment of each name) you select and delete each with the By resource name example above (under its conditions), which checks `memory.scope == SCOPE` first.

### Clean up

This deletes the Memory Bank and the Agent Runtime instance created by the quickstart. Both calls pass `force=True`, which also deletes their child resources (memories and sessions); this cannot be undone. If you used an existing instance, the example keeps it (`created_runtime_name` is `None`) and still deletes the Memory Bank created above; delete only the session created here, and only if `created_session_name` is set (by this run's session creation), with `client.sessions.delete(name=created_session_name)` (Delete a session in manage-with-api.md).

Adapted (not in the official docs): the Memory Bank is deleted in its own block, only if `created_memory_bank_name` is set, and the delete operation's `name` is printed (Notes).

```python
if created_memory_bank_name:
    operation = client.memory_banks.delete(name=created_memory_bank_name, force=True)
    print(operation.name)
```

Adapted (not in the official docs): the source's `sessions.name` is written as `created_runtime_name` (`Runtime` has no `name` field in google-cloud-agentplatform 2.10.0); the instance is deleted only if that name is set, and the delete operation's `name` is printed (Notes). Run this block even if the one above raised.

```python
if created_runtime_name:
    operation = client.runtimes.delete(name=created_runtime_name, force=True)
    print(operation.name)
```

Not in the official docs: both calls return the delete operation without waiting. Treat a resource as deleted only when its operation is done without `error`: request each printed name with the polling request under Remove memories above, on `v1beta1`, the API version the same `client` sent the deletes on, and on the same host the delete went to (for `global`, `us` or `eu`, not `LOCATION-aiplatform.googleapis.com`; the hosts are on manage-with-api.md) (`memoryBanks.operations.get` and `reasoningEngines.operations.get` are `GET v1beta1/{+name}` in Discovery `aiplatform.v1beta1`). If `GOOGLE_GENAI_API_VERSION` is set, replace `v1beta1` in the URL with its value.

## Options / Props

### Purge parameters

| Name | Type | Default | Description |
|---|---|---|---|
| `config.wait_for_completion` | — | `True` | `False` runs the purge asynchronously; `True` waits (google-cloud-agentplatform 2.10.0 `PurgeMemoriesConfig`, `types/common.py:13711`). |
| `force` | — | `False` | `False` stages the purge without executing; `True` executes. |

## Notes

- `PROJECT_ID`: Your project ID.
- `LOCATION`: Your region; see the supported regions for Memory Bank at https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations.
- `SESSIONS_NAME` (the source's placeholder): Name of the Sessions instance (Agent Runtime instance). Adapted from the official docs: the example passes the instance created above, `sessions.api_resource.name`; for an existing one pass its name, `projects/PROJECT_ID/locations/LOCATION/reasoningEngines/REASONING_ENGINE_ID` (the source writes `reasoningEngine/`; the Discovery `sessions` path uses `reasoningEngines`).
- `USER_ID`: An identifier for your user.
- `SCOPE`: (Optional with Sessions) Dictionary of at most 5 key value pairs and no `*` characters, for example `{"session_id": "MY_SESSION"}`. Only memories with the same scope are considered for consolidation. Defaults to `{"user_id": session.user_id}`. Retrieval returns only "memories that have the exact same scope (independent of order) as the retrieval request" (fetch memories page), so the examples use the same `SCOPE` to generate, create and retrieve.
- `FACT`: Pre-extracted fact to consolidate; up to 5 pre-extracted facts per request, as `{"direct_memories": [{"fact": "fact 1"}, {"fact": "fact 2"}]}`.
- `MEMORY_NAME` (the source's placeholder): Memory to delete.
- Adapted from the official docs: the source deletes `MEMORY_NAME` as given. On a shared backend a name taken from a request could point at another memory bank or another user's memory, so the example takes only the ID, builds `.../memories/ID` under `memory_bank.name` (Discovery `aiplatform.v1beta1`: `memoryBanks.memories.get` and `.delete` take `projects/{projectsId}/locations/{locationsId}/memoryBanks/{memoryBanksId}/memories/{memoriesId}`; `memory_banks.create()` returns `MemoryBank(name=operation.response.name)`, "`projects/{project}/locations/{location}/memoryBanks/{memory_bank}`"), fetches it with `memories.get` (google-cloud-agentplatform 2.10.0) and deletes it only if its `scope` is `SCOPE` ("Memories are isolated within their scope."). Not in the official docs: the pattern covers Discovery's rule for a custom `memoryId` ("This value may be up to 63 characters, and valid characters are `[a-z0-9-]`. The first character must be a letter, and the last character must be a letter or number.") and the digits the docs show (`memories/789`); the format of a generated ID is not documented, so one outside the pattern is rejected. Build `SCOPE` from the authenticated caller.
- `FILTER_STRING`: EBNF-syntax filter (https://google.aip.dev/assets/misc/ebnf-filtering.txt) against system fields: `create_time`, `update_time`, `fact` and `topics`.
- `FILTER_GROUPS`: List of dictionaries or objects filtering against memory metadata.
- Not in the official docs: the REST examples send the token of whatever credential gcloud resolves, not Application Default Credentials: the active account (`core/account`) unless `CLOUDSDK_AUTH_ACCESS_TOKEN`, `auth/access_token_file`, `auth/credential_file_override` (a hidden property, not in the help) or `auth/impersonate_service_account` overrides it (gcloud 593.0.0 `core/credentials/store.py`), and the token subshell unsets none of these. Before running, check without printing a token: `gcloud config get` for `core/account` and those three `auth/` properties, and whether `CLOUDSDK_AUTH_ACCESS_TOKEN`, `CLOUDSDK_AUTH_ACCESS_TOKEN_FILE`, `CLOUDSDK_AUTH_CREDENTIAL_FILE_OVERRIDE` and `CLOUDSDK_AUTH_IMPERSONATE_SERVICE_ACCOUNT` are set (for example `[ -n "${CLOUDSDK_AUTH_ACCESS_TOKEN+x}" ]`). That principal needs the required permissions on the project; the gcloud authorization pages (config-auth) of the gcp-cli skill cover these settings.
- Adapted from the official docs: the source's delete-by-name example has no wait step; the example adds an `operations.get` request for the printed operation name on `v1beta1` (google-genai 3.6.1 `_api_client.py` sets `api_version` to `'v1beta1'` for Agent Platform unless `GOOGLE_GENAI_API_VERSION` is set), with the token handling of the REST examples of manage-with-api.md (see its Notes); `fields` is the Discovery standard parameter "Selector specifying which fields to include in a partial response."
- The purge operation returns a purge count (`operation.response.purge_count`): the source says "The operation will return a count of how many memories were purged (if `force=True`) or would be purged if the operation was executed (if `force=False`)." Not in the official docs: Discovery (`aiplatform.v1beta1` and `aiplatform.v1`) describes `force` false only as "the purge request will be validated but not executed" and has no `PurgeMemoriesResponse` schema, and google-cloud-agentplatform 2.10.0 describes `purge_count` as "The number of memories that were purged." and types `PurgeMemoriesOperation.response` as `Optional`; the example prints no count when a done operation has no `response`.
- Adapted from the official docs: on a shared Memory Bank, `filter="FILTER_STRING"` with `force=True` purges matching memories of every scope. The example puts `scope.user_id="..."` (from `SCOPE`, the caller's) first and joins `FILTER_STRING`, a condition your server sets (never request input), with `AND` (AIP-160, https://google.aip.dev/160). It drops the source's `filter_groups=FILTER_GROUPS`, because Discovery `aiplatform.v1beta1` (`PurgeMemoriesRequest`) and the source do not say how `filter` and `filter_groups` combine. It passes `force=False` ("the purge request will be validated but not executed") instead of the source's `force=True`, and `wait_for_completion: False` instead of `True`. `scope.user_id` also matches scopes with extra keys, so the page uses the purge only to count.
- Corrected from the official docs: the purge comment was `# Set to false (default) if you want to purge memories asynchronously.`; in google-cloud-agentplatform 2.10.0 `wait_for_completion` defaults to `True` (`types/common.py:13711`).
- Not in the official docs: in google-cloud-agentplatform 2.10.0, when `wait_for_completion` has to poll, `purge()` returns the polled operation as `MemoryOperation`, whose `response` is a `Memory`; reading `purge_count` then raises `AttributeError` (measured with the 2.10.0 types; `memories.py`, `types/common.py`). Without waiting, `purge()` returns `PurgeMemoriesOperation`, whose `response` is `PurgeMemoriesResponse` (`purge_count`). Discovery has `operations.get` for both `memoryBanks/*/operations/*` and `memoryBanks/*/memories/*/operations/*`; which shape a purge operation name has is not documented.
- Not in the official docs: in google-cloud-agentplatform 2.10.0 `memories.generate` raises `RuntimeError` on an operation `error` only if it had to poll (`memories.py`), so the examples check `error` (with `wait_for_completion: False`, poll until `done` first).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/api-quickstart (retrieved 2026-11-21; required roles and the 2.12.0 note rechecked 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the delete-by-name example passed `config={ "wait_for_completion": True }` (with the comment `# Set to false (default) if you want to delete the memory asynchronously.`), and the clean-up called `client.runtimes.delete(name=sessions.name, force=True)`, which force-deletes whatever instance `sessions` holds; here two blocks delete only `created_memory_bank_name` and `created_runtime_name`, as in manage-with-api.md, each only if its name is set.
- Not in the official docs: the create example first sets `memory_bank`, `sessions`, `created_memory_bank_name` and `created_runtime_name` to `None`, and then each name only from that run's result. If `memory_banks.create()` raises, no name is kept and Clean up deletes nothing; if `runtimes.create()` raises, `created_memory_bank_name` is set and Clean up deletes that Memory Bank; if both succeed, it deletes both. Running the create example again drops these names, so run Clean up first.
- Corrected from the official docs: the create-session comment says "The name can be fetched using `sessions.name`."; in google-cloud-agentplatform 2.10.0 `Runtime` has no `name` field (its fields are `api_client`, `api_async_client` and `api_resource`), so the resource name is `sessions.api_resource.name`.
- Not in the official docs: `.page` is only the first page ("at most 3 memories" unless `page_size` is set); in google-cloud-agentplatform 2.10.0, iterating the `retrieve` pager raises `ValidationError` on page 2 (`RetrieveMemoriesConfig` has no `page_token`). To enumerate a scope, iterate `client.memory_banks.memories.list` with the `scope` filter.
- Corrected from the official docs: `memories.create` and `memories.retrieve` used `scope={"user_id": "123"}` (comment `# Retrieve memories for User ID 123.`) while generation uses `SCOPE`, so the retrieval did not return the generated memories; both use `SCOPE`.
- Not in the official docs: in google-cloud-agentplatform 2.10.0, `memories.delete`, `memory_banks.delete` and `runtimes.delete` return `DeleteMemoryOperation` / `DeleteMemoryBankOperation` / `DeleteRuntimeOperation` (`name`, `metadata`, `done`, `error`) without waiting (`memories.py`, `memory_banks.py`, `runtimes.py`).
- `REQUESTED_MEMORY_ID` and `FILTER_STRING` are variable names; assign your own values first. Adapted from the official docs: the source never assigns `SCOPE`; the create-session example sets `USER_ID` and `SCOPE = {"user_id": USER_ID}` (the default scope for memories generated from that session).
- Memories uploaded with `CreateMemory` are not consolidated with existing memories, so you can end up with duplicated memories for the same scope. They are available for similarity search and can be consolidated in later generation requests.
- Write pre-extracted facts in the same perspective configured for the scope; by default memories are first person (for example `I am a software engineer`).
- Criteria-based deletion requires at least one of `filter` or `filter_groups`. The source's example scope filter is `filter="scope.user_id=\"123\""` with `force=True`.
- Semantic removal: during generation Memory Bank may delete a memory when new information contradicts it or when the content instructs it to forget a subject (`EXPLICIT_INSTRUCTIONS` topic). Behavior depends on the configured memory topics and few-shot examples.
- `purge(force=True)`, `memories.delete`, and the cleanup calls with `force=True` are irreversible; try them in a disposable project first. For cleanup the source also suggests deleting the Google Cloud project used for the quickstart.
- The page text writes the Sessions name format as `projects/{your project}/locations/{your location}/reasoningEngine/{your reasoning engine}` (singular); the code comment in the generate call and the other pages use `reasoningEngines`. The source reads `session.response.name` here but `session.name` on the Sessions API page. Adapted from the official docs: `client.sessions.create` returns an operation (`RuntimeSessionOperation` in google-cloud-agentplatform 2.10.0) and with the default `wait_for_completion` raises `RuntimeError` on an `error` or a missing `response` (`sessions.py`); the create example keeps `session.response.name` in `created_session_name`, as in manage-with-api.md.
- The source also shows the jinja prompt template for retrieved memories, a `genai.types.Content` forget example, and links to Colab notebooks.
- Required roles (retrieved 2026-12-24): `roles/aiplatform.user` to create or update a Memory Bank or Agent Runtime instance, `roles/aiplatform.memoryUser` to read, write or generate memories, and `roles/aiplatform.sessionUser` to create and manage sessions and events. `roles/aiplatform.user` alone no longer gives access to memories or sessions. For narrower access use the `memoryEditor`, `memoryViewer`, `sessionEditor` or `sessionViewer` role.
- From google-cloud-agentplatform 2.12.0, `client.memory_banks.create()` and `client.memory_banks.list()` use the Preview `MemoryBank` resource and return `projects/{project}/locations/{location}/memoryBanks/{id}` names instead of `reasoningEngines/{id}` names. Existing `reasoningEngines/{id}` names still work with `get()`, `update()`, `delete()`, `ingest_events()` and `memories.*`; to keep the ReasoningEngine API for `create()` and `list()`, use a version before 2.12.0 (source, retrieved 2026-12-24). Not in the official docs: `create()` in 2.10.0 posts to `reasoningEngines` (`memory_banks.py`), so there `memory_bank.name` is a `reasoningEngines/{id}` name, although the docstring quoted above shows the `memoryBanks/` form. The examples use the returned names as is, so the delete and polling steps fit both; Discovery `aiplatform.v1beta1` also has `reasoningEngines.memories.operations.get`.

## Related

- [memory-bank.md](./memory-bank.md)
- [generate-memories.md](./generate-memories.md)
- [manage-with-api.md](./manage-with-api.md)
