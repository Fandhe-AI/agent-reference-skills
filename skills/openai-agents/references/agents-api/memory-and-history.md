# Memory and History

`memory` and `history` stores give a different session access to earlier context: `memory` holds editable text notes, `history` holds the conversations of the sessions attached to the store. Within one chat, send follow-ups to the existing session instead.

## Signature / Usage

Create the stores and attach them to a saved agent (sessions created with `agent_id` inherit both):

```python
history_store_id = agents.history_stores.create().id
```

```python
memory_store_id = agents.memory_stores.create().id
```

```python
agent = agents.create(
    model="gpt-6.3-astra",
    tools=[
        {"type": "history", "store_id": history_store_id},
        {"type": "memory", "store_id": memory_store_id},
    ],
)
```

Manage notes from the application (`agents = OpenAI().beta.agents`; use `OpenAI(max_retries=0)` for note edits):

```python
note = agents.memory_stores.notes.create(
    memory_store_id, path="style.md", content="Use metric units."
)
note_id = note.id
```

```python
current = agents.memory_stores.notes.retrieve(note_id, store_id=memory_store_id)
print(current.content, current.revision)
```

```python
updated = agents.memory_stores.notes.update(
    note_id,
    store_id=memory_store_id,
    content="Use metric units and Celsius.",
    expected_revision=current.revision,
)
revision = updated.revision
```

```python
agents.memory_stores.notes.delete(
    note_id, store_id=memory_store_id, expected_revision=revision
)
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `{"type": "memory"}` | tool | Search, read, create, and update notes; each note has a `path` and a `revision` |
| `{"type": "history"}` | tool | Search past conversations and read the original messages |
| `store_id` | string | Existing store of that type in the same project; omit to create a new store with the session |
| `instructions` (on `memory`) | string | What to save and when to update; custom instructions replace the default memory guidance for that session |
| `expected_revision` | integer | Required value from the last read when updating or deleting a note; prevents overwriting a concurrent change |
| `GET /v1/agents/memory_stores` / `history_stores` | endpoint | List stores; `GET` / `POST` on `/{store_id}` retrieves or updates one |

## Notes

- You cannot delete a memory store through the API; use a test project for experiments.
- `agent.tools` replaces the saved list: when overriding a saved agent's tools, include every tool you want to keep. Omit a tool when the agent does not need that source.
- The official memory / history examples run without a sandbox and disable Programmatic Tool Calling so the agent calls the tools directly.
- Memory tool responses can include the deprecated alias `memory_store_id`; use `store_id` in requests.
- The note list returns metadata only; while `has_more` is `true`, pass `last_id` as `after`. Retrieve a note to get its content and `revision`.
- On `409` or `503` from a note edit, read the note again and compare content and revision before retrying; an edit can take effect before a `503`.
- Session and store lists: pass `next` as `page` while `has_more` is `true`, even if `data` is empty.
- Sending `metadata` on a store update replaces it, so include every key to keep.
- Deleting a history store keeps the original sessions (available by session ID); delete the sessions to remove their saved work.
- Source: https://developers.openai.com/api/docs/guides/agents-api/sessions/memory-and-history (fetched 2026-12-23).

## Related

- [Configuring Agents](./configuration.md)
- [Run and Continue Sessions](./sessions.md)
- [Manage Sessions](./manage-sessions.md)
