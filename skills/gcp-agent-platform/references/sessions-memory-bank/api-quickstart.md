---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/api-quickstart
---

# Memory Bank API quickstart

Use the Agent Platform SDK (`agentplatform`) to call Memory Bank directly: generate memories from Sessions events, upload memories, retrieve them and remove them. Use this path if you do not want an agent framework to orchestrate the calls, or you use a framework other than the Agent Development Kit (ADK). Complete "Set up for Memory Bank" first.

## Signature / Usage

### Create a Memory Bank instance and a Sessions instance

Requires ADC (gcp-auth.md in overview-setup-sdk).

```python
import agentplatform

client = agentplatform.Client(
  project="PROJECT_ID",
  location="LOCATION"
)

memory_bank = client.memory_banks.create()
sessions = client.runtimes.create()
```

### Create a session and append events

Memories generated from the session are keyed by the scope `{"user_id": "USER_ID"}` unless you provide a scope when generating. In a shared service, set `user_id` and `scope` on the server from the authenticated caller, not from client input (not in the official docs).

Adapted (not in the official docs): the comment's `sessions.name` is written as `sessions.api_resource.name`, the resource name of the `Runtime` that `client.runtimes.create()` returns in google-cloud-agentplatform 2.10.0 (Notes).

```python
session = client.sessions.create(
  # The name can be fetched using `sessions.api_resource.name`.
  name="SESSIONS_NAME",
  user_id="USER_ID"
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

```python
memory = client.memory_banks.memories.create(
    name=memory_bank.name,
    fact="This is a fact.",
    scope={"user_id": "123"}
)
```

### Retrieve memories

```python
# Retrieve memories for User ID 123.
retrieved_memories = client.memory_banks.memories.retrieve(
    name=memory_bank.name,
    scope={"user_id": "123"}
).page
```

### Remove memories

By resource name:

Adapted (not in the official docs): removed `config={"wait_for_completion": True}` (and its comment), because in google-cloud-agentplatform 2.10.0 the config of `memories.delete` (`DeleteMemoryConfig`) has only `http_options` and the SDK models reject unknown fields.

```python
client.memory_banks.memories.delete(
    name=MEMORY_NAME,
)
```

By criteria:

```python
operation = client.memory_banks.memories.purge(
    name=memory_bank.name,
    # Specify at least one of `filter` or `filter_groups`.
    filter="FILTER_STRING",
    filter_groups=FILTER_GROUPS,
    # Set to false (default) if you want to stage but not execute the purge operation.
    force=True,
    config={
        # Set to false (default) if you want to purge memories asynchronously.
        "wait_for_completion": True
    }
)
```

### Clean up

This deletes the Memory Bank and the Agent Runtime instance created by the quickstart. Both calls pass `force=True`, which also deletes their child resources (memories and sessions); this cannot be undone.

Adapted (not in the official docs): `sessions.name` is written as `sessions.api_resource.name`, because `client.runtimes.create()` returns a `Runtime` whose resource name is `api_resource.name` (it has no `name` field) in google-cloud-agentplatform 2.10.0.

```python
client.memory_banks.delete(name=memory_bank.name, force=True)
client.runtimes.delete(name=sessions.api_resource.name, force=True)
```

## Options / Props

### Purge config

| Name | Type | Default | Description |
|---|---|---|---|
| `wait_for_completion` | — | `False` | `False` runs the purge asynchronously; `True` waits. |
| `force` | — | `False` | `False` stages the purge without executing; `True` executes. |

## Notes

- `PROJECT_ID`: Your project ID.
- `LOCATION`: Your region; see the supported regions for Memory Bank at https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations.
- `SESSIONS_NAME`: Name of the Sessions instance (Agent Runtime instance) you created (`sessions.api_resource.name`) or an existing one, `projects/PROJECT_ID/locations/LOCATION/reasoningEngines/REASONING_ENGINE_ID` (the source writes `reasoningEngine/`; the Discovery `sessions` path uses `reasoningEngines`).
- `USER_ID`: An identifier for your user.
- `SCOPE`: (Optional with Sessions) Dictionary of at most 5 key value pairs and no `*` characters, for example `{"session_id": "MY_SESSION"}`. Only memories with the same scope are considered for consolidation. Defaults to `{"user_id": session.user_id}`.
- `FACT`: Pre-extracted fact to consolidate; up to 5 pre-extracted facts per request, as `{"direct_memories": [{"fact": "fact 1"}, {"fact": "fact 2"}]}`.
- `MEMORY_NAME`: Memory to delete.
- `FILTER_STRING`: EBNF-syntax filter (https://google.aip.dev/assets/misc/ebnf-filtering.txt) against system fields: `create_time`, `update_time`, `fact` and `topics`.
- `FILTER_GROUPS`: List of dictionaries or objects filtering against memory metadata.
- The purge operation returns a purge count (`operation.response.purge_count`).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/api-quickstart (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the delete-by-name example passed `config={ "wait_for_completion": True }` (with the comment `# Set to false (default) if you want to delete the memory asynchronously.`), and the clean-up called `client.runtimes.delete(name=sessions.name, force=True)`.
- Corrected from the official docs: the create-session comment says "The name can be fetched using `sessions.name`."; in google-cloud-agentplatform 2.10.0 `Runtime` has no `name` field (its fields are `api_client`, `api_async_client` and `api_resource`), so the resource name is `sessions.api_resource.name`.
- `SCOPE`, `MEMORY_NAME` and `FILTER_GROUPS` are written as variable names, as in the source; assign your own values first.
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
