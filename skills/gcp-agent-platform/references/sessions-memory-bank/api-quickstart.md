---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/api-quickstart
---

# Memory Bank API quickstart

Use the Agent Platform SDK (`agentplatform`) to call Memory Bank directly: generate memories from Sessions events, upload memories, retrieve them and remove them. Use this path if you do not want an agent framework to orchestrate the calls, or you use a framework other than the Agent Development Kit (ADK). Complete "Set up for Memory Bank" first.

## Signature / Usage

### Create a Memory Bank instance and a Sessions instance

Requires ADC (gcp-auth.md in overview-setup-sdk). To use an existing instance, put `sessions = client.runtimes.get(name="projects/PROJECT_ID/locations/LOCATION/reasoningEngines/REASONING_ENGINE_ID")` and `created_runtime_name = None` in place of the `client.runtimes.create()` and `created_runtime_name = sessions.api_resource.name` lines (not in the official docs; `Runtimes.get(*, name, config)` returns a `Runtime` in google-cloud-agentplatform 2.10.0).

Adapted (not in the official docs): the created instances' names are saved in `created_memory_bank_name` and `created_runtime_name`, which Clean up checks. These and `memory_bank` and `sessions` are first reset to `None`, so a rerun that fails keeps no names from an earlier run; run Clean up before running this again (Notes).

```python
import agentplatform

client = agentplatform.Client(
  project="PROJECT_ID",
  location="LOCATION"
)

memory_bank = sessions = created_memory_bank_name = created_runtime_name = None
memory_bank = client.memory_banks.create()
created_memory_bank_name = memory_bank.name
sessions = client.runtimes.create()
created_runtime_name = sessions.api_resource.name
```

### Create a session and append events

Memories generated from the session are keyed by the scope `{"user_id": "USER_ID"}` unless you provide a scope when generating. In a shared service, set `user_id` and `scope` on the server from the authenticated caller's key (an internal ID assigned to exactly one authenticated principal and never reused (e.g. a user-table primary key), looked up from the verified token), not from client input (not in the official docs).

Adapted (not in the official docs): the comment's `sessions.name` is written as `sessions.api_resource.name`, the resource name of the `Runtime` that `client.runtimes.create()` returns in google-cloud-agentplatform 2.10.0 (Notes). `USER_ID` and `SCOPE = {"user_id": USER_ID}` are defined first, and the session is created with `user_id=USER_ID`, so the later examples use the same scope (Notes). `name` is `sessions.api_resource.name`, the instance created (or got) above (Notes).

```python
USER_ID = "USER_ID"
SCOPE = {"user_id": USER_ID}

session = client.sessions.create(
  # The name can be fetched using `sessions.api_resource.name`.
  name=sessions.api_resource.name,
  user_id=USER_ID
)
```

```python
import datetime

client.sessions.events.append(
  name=session.response.name,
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

Caution (not in the official docs): the session was created above for `USER_ID`. In a shared service, build `SCOPE` on the server from the authenticated caller (here `{"user_id": USER_ID}`), and if the session name comes from a request, first check that the session's `user_id` is that caller, as in [generate-memories.md](./generate-memories.md).

```python
client.memory_banks.memories.generate(
  name=memory_bank.name,
  vertex_session_source={
    # `session` should have the format "projects/.../locations/.../reasoningEngines/.../sessions/...".
    "session": session.response.name
  },
  # Optional when using Sessions. Defaults to {"user_id": session.user_id}.
  scope=SCOPE
)
```

### Upload memories

Provide pre-extracted facts to consolidate with existing memories:

```python
client.memory_banks.memories.generate(
    name=memory_bank.name,
    direct_memories_source={"direct_memories": [{"fact": "FACT"}]},
    scope=SCOPE
)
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

Adapted (not in the official docs): removed `config={"wait_for_completion": True}` (and its comment), because in google-cloud-agentplatform 2.10.0 the config of `memories.delete` (`DeleteMemoryConfig`) has only `http_options` and the SDK models reject unknown fields. The example stops with `PermissionError` unless `MEMORY_NAME` is a memory directly under `memory_bank.name` (non-empty ID without `/`, `?` or `#`) and that memory's `scope` equals `SCOPE`; the same `MEMORY_NAME` is fetched and deleted. The returned operation is saved and its `name` printed (Notes).

```python
parent, sep, memory_id = MEMORY_NAME.rpartition("/memories/")
if not sep or not parent or parent != memory_bank.name or not memory_id or any(c in memory_id for c in "/?#"):
    raise PermissionError("MEMORY_NAME is not a memory of this Memory Bank")
memory = client.memory_banks.memories.get(name=MEMORY_NAME)
if memory.scope != SCOPE:
    raise PermissionError("the memory is not in this scope")
operation = client.memory_banks.memories.delete(
    name=MEMORY_NAME,
)
print(operation.name)
```

Not in the official docs: the call returns the operation without waiting; check it as in Clean up below.

By criteria:

Adapted (not in the official docs): this is a dry run (`force=False`) that does not wait and prints how many memories would be purged, or the operation name if it is not done yet. The filter always starts with the caller's scope, `scope.user_id="..."` (the form of the source's scope example), joined with `AND` to the value of `FILTER_STRING`, a non-empty condition your server sets (never request input); for a scope-only purge drop the `AND ({FILTER_STRING})` part. `filter_groups` is not passed, because how it combines with `filter` is not documented, so the scope could not be guaranteed. A `SCOPE` other than `{"user_id": ...}`, or a user ID with `"` or `\`, stops the example, and the `wait_for_completion` comment is corrected (Notes).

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
    print(operation.response.purge_count)
else:
    print(operation.name)
```

Not in the official docs: if a name is printed, poll it with `operations.get` (`GET v1beta1/{+name}`, Discovery `aiplatform.v1beta1`) until `done`, stop on `error`, and read `response.purgeCount`. Do not rerun it with `force=True`: `scope.user_id="..."` also matches memories whose scope has other keys (such as `session_id`), Discovery documents no exact-scope purge filter, and the dry run does not fix the set (with `force` false the request "will be validated but not executed", Discovery `aiplatform.v1beta1`), so a forced purge can irreversibly delete other scopes' memories and ones generated after the dry run. To delete, iterate `client.memory_banks.memories.list` over all pages (`filter` supports `scope` "as a JSON string with equality match only" and `topics`), keep the names you select and delete each with the By resource name example above, which checks `memory.scope == SCOPE` first.

### Clean up

This deletes the Memory Bank and the Agent Runtime instance created by the quickstart. Both calls pass `force=True`, which also deletes their child resources (memories and sessions); this cannot be undone. If you used an existing instance, the example keeps it (`created_runtime_name` is `None`) and still deletes the Memory Bank created above; delete only the session created here with `client.sessions.delete(name=session.response.name)` (Delete a session in manage-with-api.md).

Adapted (not in the official docs): `sessions.name` is written as `sessions.api_resource.name`, because `client.runtimes.create()` returns a `Runtime` whose resource name is `api_resource.name` (it has no `name` field) in google-cloud-agentplatform 2.10.0. Each delete operation is saved and its `name` printed. Each instance is deleted on its own, only if its saved name (`created_memory_bank_name`, `created_runtime_name`) is set and equals `memory_bank.name` or `sessions.api_resource.name`; a missing name (for example after `client.runtimes.create()` failed) skips only that instance, and a mismatch prints a message and skips it (Notes).

```python
bank_name = globals().get("created_memory_bank_name")
if bank_name and bank_name == memory_bank.name:
    operation = client.memory_banks.delete(name=bank_name, force=True)
    print(operation.name)
elif bank_name:
    print("memory_bank is not the bank created on this page; not deleted")
name = globals().get("created_runtime_name")
if name and name == sessions.api_resource.name:
    operation = client.runtimes.delete(name=name, force=True)
    print(operation.name)
elif name:
    print("sessions is not the instance created on this page; not deleted")
```

Not in the official docs: both calls return the delete operation without waiting. Treat a resource as deleted only when its operation is done without `error`: request each printed name as in Wait for the operation on manage-deployed-agents.md in agent-runtime-deploy-manage (`memoryBanks.operations.get` and `reasoningEngines.operations.get` are `GET v1/{+name}` in Discovery `aiplatform.v1`).

## Options / Props

### Purge config

| Name | Type | Default | Description |
|---|---|---|---|
| `wait_for_completion` | — | `True` | `False` runs the purge asynchronously; `True` waits (google-cloud-agentplatform 2.10.0 `PurgeMemoriesConfig`, `types/common.py:13711`). |
| `force` | — | `False` | `False` stages the purge without executing; `True` executes. |

## Notes

- `PROJECT_ID`: Your project ID.
- `LOCATION`: Your region; see the supported regions for Memory Bank at https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations.
- `SESSIONS_NAME` (the source's placeholder): Name of the Sessions instance (Agent Runtime instance). Adapted from the official docs: the example passes the instance created above, `sessions.api_resource.name`; for an existing one pass its name, `projects/PROJECT_ID/locations/LOCATION/reasoningEngines/REASONING_ENGINE_ID` (the source writes `reasoningEngine/`; the Discovery `sessions` path uses `reasoningEngines`).
- `USER_ID`: An identifier for your user.
- `SCOPE`: (Optional with Sessions) Dictionary of at most 5 key value pairs and no `*` characters, for example `{"session_id": "MY_SESSION"}`. Only memories with the same scope are considered for consolidation. Defaults to `{"user_id": session.user_id}`. Retrieval returns only "memories that have the exact same scope (independent of order) as the retrieval request" (fetch memories page), so the examples use the same `SCOPE` to generate, create and retrieve.
- `FACT`: Pre-extracted fact to consolidate; up to 5 pre-extracted facts per request, as `{"direct_memories": [{"fact": "fact 1"}, {"fact": "fact 2"}]}`.
- `MEMORY_NAME`: Memory to delete.
- Adapted from the official docs: the source deletes `MEMORY_NAME` as given. On a shared backend a name taken from a request could point at another memory bank or another user's memory, so the example requires the part before the last `/memories/` to equal `memory_bank.name` and the ID after it to be non-empty without `/`, and passes that same name to get and delete (Discovery `aiplatform.v1beta1`: `memoryBanks.memories.get` and `.delete` take `projects/{projectsId}/locations/{locationsId}/memoryBanks/{memoryBanksId}/memories/{memoriesId}`; `memory_banks.create()` returns `MemoryBank(name=operation.response.name)`, "`projects/{project}/locations/{location}/memoryBanks/{memory_bank}`"), fetches it with `memories.get` (google-cloud-agentplatform 2.10.0) and deletes it only if its `scope` is `SCOPE` ("Memories are isolated within their scope."). A name in the source's and the `Memory.name` description's form, `.../reasoningEngines/{reasoning_engine}/memories/{memory}`, is rejected, since these paths use `.../memoryBanks/...`; whether the `memory_banks` calls return names in that form is not documented. `?` and `#` are rejected because the SDK puts the name into the request path as is. Build `SCOPE` from the authenticated caller.
- `FILTER_STRING`: EBNF-syntax filter (https://google.aip.dev/assets/misc/ebnf-filtering.txt) against system fields: `create_time`, `update_time`, `fact` and `topics`.
- `FILTER_GROUPS`: List of dictionaries or objects filtering against memory metadata.
- The purge operation returns a purge count (`operation.response.purge_count`).
- Adapted from the official docs: on a shared Memory Bank, `filter="FILTER_STRING"` with `force=True` purges matching memories of every scope. The example puts `scope.user_id="..."` (from `SCOPE`, the caller's) first and joins `FILTER_STRING`, a condition your server sets (never request input), with `AND` (AIP-160, https://google.aip.dev/160). It drops the source's `filter_groups=FILTER_GROUPS`, because Discovery `aiplatform.v1beta1` (`PurgeMemoriesRequest`) and the source do not say how `filter` and `filter_groups` combine. It passes `force=False` ("the purge request will be validated but not executed") instead of the source's `force=True`, and `wait_for_completion: False` instead of `True`. `scope.user_id` also matches scopes with extra keys, so the page uses the purge only to count.
- Corrected from the official docs: the purge comment was `# Set to false (default) if you want to purge memories asynchronously.`; in google-cloud-agentplatform 2.10.0 `wait_for_completion` defaults to `True` (`types/common.py:13711`).
- Not in the official docs: in google-cloud-agentplatform 2.10.0, when `wait_for_completion` has to poll, `purge()` returns the polled operation as `MemoryOperation`, whose `response` is a `Memory`; reading `purge_count` then raises `AttributeError` (measured with the 2.10.0 types; `memories.py`, `types/common.py`). Without waiting, `purge()` returns `PurgeMemoriesOperation`, whose `response` is `PurgeMemoriesResponse` (`purge_count`). Discovery has `operations.get` for both `memoryBanks/*/operations/*` and `memoryBanks/*/memories/*/operations/*`; which shape a purge operation name has is not documented.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/api-quickstart (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the delete-by-name example passed `config={ "wait_for_completion": True }` (with the comment `# Set to false (default) if you want to delete the memory asynchronously.`), and the clean-up called `client.runtimes.delete(name=sessions.name, force=True)`, which force-deletes whatever instance `sessions` holds; here it deletes only `created_memory_bank_name` and `created_runtime_name`, as in manage-with-api.md, each on its own: a name that is not set or does not match skips only that instance.
- Not in the official docs: the create example sets `memory_bank`, `sessions`, `created_memory_bank_name` and `created_runtime_name` to `None` before `create()`, and each name only from that run's result, so after a rerun in the same Python session in which `create()` raises, Clean up deletes nothing. A rerun also drops the earlier run's names, so Clean up no longer deletes those instances: run Clean up before running the create example again.
- Corrected from the official docs: the create-session comment says "The name can be fetched using `sessions.name`."; in google-cloud-agentplatform 2.10.0 `Runtime` has no `name` field (its fields are `api_client`, `api_async_client` and `api_resource`), so the resource name is `sessions.api_resource.name`.
- Not in the official docs: `.page` is only the first page ("at most 3 memories" unless `page_size` is set); in google-cloud-agentplatform 2.10.0, iterating the `retrieve` pager raises `ValidationError` on page 2 (`RetrieveMemoriesConfig` has no `page_token`). To enumerate a scope, iterate `client.memory_banks.memories.list` with the `scope` filter.
- Corrected from the official docs: `memories.create` and `memories.retrieve` used `scope={"user_id": "123"}` (comment `# Retrieve memories for User ID 123.`) while generation uses `SCOPE`, so the retrieval did not return the generated memories; both use `SCOPE`.
- Not in the official docs: in google-cloud-agentplatform 2.10.0, `memories.delete`, `memory_banks.delete` and `runtimes.delete` return `DeleteMemoryOperation` / `DeleteMemoryBankOperation` / `DeleteRuntimeOperation` (`name`, `metadata`, `done`, `error`) without waiting (`memories.py`, `memory_banks.py`, `runtimes.py`).
- `MEMORY_NAME` is written as a variable name, as in the source, and the purge example uses `FILTER_STRING` as one too; assign your own values first. Adapted from the official docs: the source never assigns `SCOPE`; the create-session example sets `USER_ID` and `SCOPE = {"user_id": USER_ID}` (the default scope for memories generated from that session).
- Memories uploaded with `CreateMemory` are not consolidated with existing memories, so you can end up with duplicated memories for the same scope. They are available for similarity search and can be consolidated in later generation requests.
- Write pre-extracted facts in the same perspective configured for the scope; by default memories are first person (for example `I am a software engineer`).
- Criteria-based deletion requires at least one of `filter` or `filter_groups`. The source's example scope filter is `filter="scope.user_id=\"123\""` with `force=True`.
- Semantic removal: during generation Memory Bank may delete a memory when new information contradicts it or when the content instructs it to forget a subject (`EXPLICIT_INSTRUCTIONS` topic). Behavior depends on the configured memory topics and few-shot examples.
- `purge(force=True)`, `memories.delete`, and the cleanup calls with `force=True` are irreversible; try them in a disposable project first. For cleanup the source also suggests deleting the Google Cloud project used for the quickstart.
- The page text writes the Sessions name format as `projects/{your project}/locations/{your location}/reasoningEngine/{your reasoning engine}` (singular); the code comment in the generate call and the other pages use `reasoningEngines`. The code samples read `session.response.name` here but `session.name` on the Sessions API page; both are kept as written.
- The source also shows the jinja prompt template for retrieved memories, a `genai.types.Content` forget example, and links to Colab notebooks.

## Related

- [memory-bank.md](./memory-bank.md)
- [generate-memories.md](./generate-memories.md)
- [manage-with-api.md](./manage-with-api.md)
