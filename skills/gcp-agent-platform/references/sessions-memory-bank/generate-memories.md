---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/generate-memories
---

# Generate memories

How Memory Bank constructs long-term memories from conversations: extraction against memory topics, consolidation with existing memories for the same scope, metadata, per-request topic filtering, triggering (`GenerateMemories` or `IngestEvents`), background generation, and the three data sources (events in the payload, Agent Platform Sessions, pre-extracted facts), plus multimodal input.

## Signature / Usage

### Memory topics

Managed topic, as a dictionary:

```python
memory_topic = {
    "managed_memory_topic": {
        "managed_topic_enum": "USER_PERSONAL_INFO"
    }
}
```

Custom topic, as a dictionary (recommended together with few-shot examples):

```python
memory_topic = {
    "custom_memory_topic": {
        "label": "business_feedback",
        "description": """Specific user feedback about their experience
        at the coffee shop. This includes opinions on drinks, food,
        pastries, ambiance, staff friendliness, service speed,
        cleanliness, and any suggestions for improvement."""
    }
}
```

By default all four managed topics are persisted, equivalent to:

```python
memory_topics = [
    {"managed_memory_topic": {"managed_topic_enum": "USER_PERSONAL_INFO"}},
    {"managed_memory_topic": {"managed_topic_enum": "USER_PREFERENCES"}},
    {"managed_memory_topic": {"managed_topic_enum": "KEY_CONVERSATION_DETAILS"}},
    {"managed_memory_topic": {"managed_topic_enum": "EXPLICIT_INSTRUCTIONS"}},
]
```

Set topics in the customization configuration when you set up Memory Bank.

### Metadata and allowed topics (fragments of a generate call)

```text
client.memory_banks.memories.generate(
    ...,
    config={
        "metadata": {
            "my_string_key": {"string_value": "my_string_value"},
            "my_double_key": {"double_value": 123.456},
            "my_boolean_key": {"bool_value": True},
            "my_timestamp_key": {
                "timestamp_value": datetime.datetime(
                    2027, 1, 1, 12, 30, 00, tzinfo=datetime.timezone.utc
                )
            }
        },
        "metadata_merge_strategy": "MERGE"
    },
)
```

```text
client.memory_banks.memories.generate(
    ...,
    config={
        "allowed_topics": [
            {"managed_memory_topic": "USER_PERSONAL_INFO"},
            {"custom_memory_topic_label": "business_feedback"}
        ]
    },
)
```

### Run in the background and disable consolidation

Adapted (not in the official docs): the returned operation is kept in `operation` and its `name` is printed, so the background generation can be tracked as in the Notes (`generate()` returns a `GenerateMemoriesOperation`, which has `name`, in google-cloud-agentplatform 2.10.0).

```text
operation = client.memory_banks.memories.generate(
    ...,
    config={
        "wait_for_completion": False
    }
)
print(operation.name)
```

Adapted (not in the official docs): added the comma after `...` (Notes).

```text
client.memory_banks.memories.generate(
    ...,
    config={
        "disable_consolidation": True
    }
)
```

### Data source: events in the payload

Requires ADC (gcp-auth.md in overview-setup-sdk). In this and the following examples, `client` and `memory_bank` are the `agentplatform.Client` and the Memory Bank instance (`memory_bank = client.memory_banks.create()`) created in [api-quickstart.md](./api-quickstart.md); the official page does not define them.

Adapted (not in the official docs): `"events": EVENTS` is written as `"events": events`, because the block defines the list as `events` and `EVENTS` is undefined. `SCOPE` is first built from `AUTHENTICATED_USER_ID`, and an empty ID stops the example (Notes). The returned operation's `error` is checked (Notes).

```python
if not AUTHENTICATED_USER_ID:
    raise PermissionError("no authenticated user")
SCOPE = {"user_id": AUTHENTICATED_USER_ID}
events =  [
  {
    "content": {
      "role": "user",
      "parts": [
        {"text": "I work with LLM agents!"}
      ]
    }
  }
]

operation = client.memory_banks.memories.generate(
    name=memory_bank.name,
    direct_contents_source={
      "events": events
    },
    # For example, `scope={"user_id": "123"}`.
    scope=SCOPE,
    config={
        "wait_for_completion": True
    }
)
if operation.error:
    raise SystemExit(f"memory generation failed: {operation.error}")
```

### Data source: Agent Platform Sessions

Not in the official docs: the session check below is only as strong as the guarantee that a session name is not reused in the Runtime after a delete or TTL expiry; see Create a session in [manage-with-api.md](./manage-with-api.md).

Adapted (not in the official docs): `REQUESTED_SESSION_ID` is only the session ID (the last segment of the session name) from the request. `owned_session_name` stops with `PermissionError` unless the whole ID matches the pattern (Notes), builds the name under `ALLOWED_RUNTIME_NAME`, the Runtime name your server chose (`sessions.api_resource.name` in [api-quickstart.md](./api-quickstart.md)), fetches it with `client.sessions.get` and compares its `user_id` with `AUTHENTICATED_USER_ID`, the user ID your server took from the caller's authentication (an internal ID assigned to exactly one authenticated principal and never reused (e.g. a user-table primary key), looked up from the verified token, never from request input; store, compare and build `SCOPE` with it). An empty ID or a mismatch stops the example; the built name is what `generate` gets, and `SCOPE` is built from that user ID (Notes). The returned operation's `error` is checked (Notes).

```python
import re


def owned_session_name(session_id):
    if not ALLOWED_RUNTIME_NAME or not isinstance(session_id, str) or not re.fullmatch("[a-z0-9]([a-z0-9-]{0,61}[a-z0-9])?", session_id):
        raise PermissionError("not a session ID")
    name = f"{ALLOWED_RUNTIME_NAME}/sessions/{session_id}"
    session = client.sessions.get(name=name)
    if not AUTHENTICATED_USER_ID or session.user_id != AUTHENTICATED_USER_ID:
        raise PermissionError("the session does not belong to the caller")
    return name


session_name = owned_session_name(REQUESTED_SESSION_ID)
SCOPE = {"user_id": AUTHENTICATED_USER_ID}

operation = client.memory_banks.memories.generate(
  name=memory_bank.name,
  vertex_session_source={
      # For example, projects/.../locations/.../reasoningEngines/.../sessions/...
      "session": session_name
  },
  # Optional when using Sessions. Defaults to {"user_id": session.user_id}.
  scope=SCOPE,
  config={
      "wait_for_completion": True
  }
)
if operation.error:
    raise SystemExit(f"memory generation failed: {operation.error}")
```

Optionally restrict to a time range of session events; if omitted, all events in the session are included.

Adapted (not in the official docs): the source comment says "last hour" but `seconds=24 * 60` is 24 minutes; changed to `seconds=60 * 60`. It calls `owned_session_name` (above) first. The returned operation's `error` is checked (Notes).

```python
import datetime

session_name = owned_session_name(REQUESTED_SESSION_ID)
SCOPE = {"user_id": AUTHENTICATED_USER_ID}

operation = client.memory_banks.memories.generate(
  name=memory_bank.name,
  vertex_session_source={
      "session": session_name,
      # Extract memories from the last hour of events.
      "start_time": datetime.datetime.now(tz=datetime.timezone.utc) - datetime.timedelta(seconds=60 * 60),
      "end_time": datetime.datetime.now(tz=datetime.timezone.utc)
  },
  scope=SCOPE
)
if operation.error:
    raise SystemExit(f"memory generation failed: {operation.error}")
```

### Data source: pre-extracted facts

Adapted (not in the official docs): `SCOPE` is first built from `AUTHENTICATED_USER_ID`, and an empty ID stops the example (Notes). The returned operation's `error` is checked (Notes).

```python
if not AUTHENTICATED_USER_ID:
    raise PermissionError("no authenticated user")
SCOPE = {"user_id": AUTHENTICATED_USER_ID}
operation = client.memory_banks.memories.generate(
    name=memory_bank.name,
    direct_memories_source={"direct_memories": [{"fact": "FACT"}]},
    scope=SCOPE
)
if operation.error:
    raise SystemExit(f"memory generation failed: {operation.error}")
```

### Multimodal input

`file_name` is the path of a local image file (the example sends it as `image/jpeg`); the official example does not assign it. Not in the official docs: this block only builds `events`; to send them, use it in place of the `events = [...]` assignment in the events example above, which passes them as `direct_contents_source={"events": events}` with `scope=SCOPE`.

```python
with open(file_name, "rb") as f:
    inline_data = f.read()

events =  [
  {
    "content": {
      "role": "user",
      "parts": [
        {"text": "This is my dog"},
        {
          "inline_data": {
            "mime_type": "image/jpeg",
            "data": inline_data
          }
        },
        {
          "file_data": {
            "file_uri": "gs://cloud-samples-data/generative-ai/image/dog.jpg",
            "mime_type": "image/jpeg"
          }
        },
      ]
    }
  }
]
```

## Options / Props

| Name | Type | Default | Description |
|---|---|---|---|
| `metadata_merge_strategy` | — | `MERGE` | `MERGE`: Combine new metadata with existing metadata; an existing key is overwritten by the new value. `OVERWRITE`: Replace the metadata of the updated memories with the new metadata. `REQUIRE_EXACT_MATCH`: Restrict consolidation to memories whose metadata exactly matches the request; others are not eligible and are not updated. |
| `direct_contents_source.events` | — | — | Events (`Content` dictionaries or objects) provided in the payload, for use with a session store other than Agent Platform Sessions. |
| `vertex_session_source.session` | — | — | Fully qualified session name. Optional `start_time` and `end_time` select a range of events. |
| `direct_memories_source.direct_memories` | — | — | Pre-extracted facts (`{"fact": ...}`); up to 5 per request. |
| `scope` | Dictionary | With Sessions, `{"user_id": session.user_id}` | Identifies the memory collection; only memories with the same scope are consolidated. Required for the other two sources (google-cloud-agentplatform 2.10.0: "This is optional if vertex_session_source is used, otherwise it must be specified."). An explicit `scope` overrides the default. |
| `config.wait_for_completion` | — | `True` | `True` blocks and polls the long-running operation; `False` runs generation in the background. |
| `config.disable_consolidation` | — | — | `True` extracts only, without consolidation. |
| `config.allowed_topics` | — | — | Restrict extraction for one request to a subset of the configured topics. |

## Notes

- Managed memory topics (`managed_topic_enum`):
  - `USER_PERSONAL_INFO`: Significant information about the user, like names, relationships, hobbies and important dates (for example "I work at Google").
  - `USER_PREFERENCES`: Stated or implied likes, dislikes, preferred styles or patterns (for example "I prefer the middle seat.").
  - `KEY_CONVERSATION_DETAILS`: Important milestones or conclusions within the dialogue, such as task outcomes.
  - `EXPLICIT_INSTRUCTIONS`: Information the user explicitly asks the agent to remember or forget.
- Memory metadata value types:
  - `string_value`: string
  - `double_value`: double
  - `bool_value`: boolean
  - `timestamp_value`: timestamp
- Generated memory `action`:
  - `CREATED`: A new memory was added for a novel concept.
  - `UPDATED`: An existing memory covering similar concepts was updated; its fact may change or stay the same.
  - `DELETED`: An existing memory was deleted because it contradicted newly extracted information.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/generate-memories (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the payload example passed `"events": EVENTS` after defining `events =  [`.
- Adapted from the official docs: the source's `wait_for_completion: False` fragment discards the return value of `generate()`; the example keeps it and prints `operation.name` (`def generate(...) -> types.GenerateMemoriesOperation` in `memories.py`; `GenerateMemoriesOperation.name` in `types/common.py`).
- Corrected from the official docs: the source's disable-consolidation fragment has no comma between `...` and `config=` (its `wait_for_completion` fragment has one); the comma is added here.
- `file_name` is written as a variable name, as in the source; assign your own value first.
- Adapted from the official docs: the source leaves `SCOPE` undefined; the events, Sessions and pre-extracted facts examples set `SCOPE = {"user_id": AUTHENTICATED_USER_ID}` per request and stop on an empty ID.
- Adapted from the official docs: the Sessions examples take the session name and `SCOPE` independently, so a session name from a request could add another user's conversation to the caller's memories. They take only an ID from the request, build the name under `ALLOWED_RUNTIME_NAME`, and first call `client.sessions.get`, which in google-cloud-agentplatform 2.10.0 returns `types.Session` with `user_id` ("Required. Immutable. String id provided by the user"), check it against `AUTHENTICATED_USER_ID`, and build `SCOPE` from that ID. They pass the name they built to `generate`. Not in the official docs: the pattern is Discovery's rule for a custom `sessionId` ("This value may be up to 63 characters, and valid characters are `[a-z0-9-]`. The first and last characters must be a letter or number.", `aiplatform.v1beta1`); the format of a generated ID is not documented, so one outside the pattern is rejected.
- Corrected from the official docs: the time-range example comment "Extract memories from the last hour of events." was paired with `datetime.timedelta(seconds=24 * 60)` (24 minutes); the sample here uses `seconds=60 * 60`.
- Not every interaction creates or updates memories: Memory Bank only persists information judged valuable for future interactions and matching at least one of the instance's memory topics. Sensitive or personal data is instructed to be excluded but the system is not infallible, so assume some may be stored.
- By default consolidation considers all existing memories for the same scope; only the most recent revision of a memory is used for comparison. Increase `revisions_per_candidate_count` when you create the instance to include more history. Each memory revision records `extracted_memories` (extraction output) and `fact` (consolidation output).
- `GenerateMemories` is a long-running operation; `client.memory_banks.memories.generate` blocks and polls by default. Not in the official docs: in google-cloud-agentplatform 2.10.0 `memories.generate` raises `RuntimeError` on an operation `error` only if it had to poll (`memories.py`), so the examples check `error` (with `wait_for_completion: False`, poll until `done` first: request the printed `operation.name` as in Remove memories in [api-quickstart.md](./api-quickstart.md#remove-memories)). For production agents the source recommends `wait_for_completion` set to `False`, or `IngestEvents`, which decouples ingestion from generation and processes in the background by default.
- `GenerateMemories` ingests data and generates immediately; `IngestEvents` ingests continuously and generates when your triggering criteria (volume or time) are met.
- Use a scope such as `{"user_id": "123", "session_id": "456"}` for session-level memories. `DELETED` memories return 404 on retrieval; use the get-memory call for `CREATED` or `UPDATED` ones.
- Only text, inline files and file data are used for extraction; function calls and responses are ignored. Memories can be extracted from user-provided images, video and audio.
- Fragments containing `...` and the memory revisions and operation output examples are shown as `text` or omitted; the source also shows class-based (`agentplatform.types`) equivalents of every dictionary example.
- Direct pre-extracted memories and the `REQUIRE_EXACT_MATCH` strategy are the controls for human-in-the-loop extraction and granular consolidation.

## Related

- [memory-bank.md](./memory-bank.md)
- [api-quickstart.md](./api-quickstart.md)
- [sessions.md](./sessions.md)
