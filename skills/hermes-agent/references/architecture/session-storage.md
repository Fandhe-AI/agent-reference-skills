# Session Storage

Hermes Agent persists session metadata, full message history and model configuration in a SQLite database (`state.db`, WAL mode) shared by CLI and gateway sessions. Source: the storage contracts in `persistence/`, the entry point `persistence_assembly.py` (`open_persistence`, `open_persistence_reader`) and the SQLite backend in `persistence/sqlite/`.

## Signature / Usage

Adapted (not in the official docs): the official first block calls `store.close()` before the later snippets use `store`; it is moved to the end of the last snippet so the blocks run in order. The three `open_persistence(...)` lines are alternative ways to open a store (pick one), as on the official page.

```python
from pathlib import Path
from persistence_assembly import open_persistence, open_persistence_reader, profile_scope

store = open_persistence(profile_scope())          # Default: get_hermes_home() / "state.db"
store = open_persistence(profile_scope("coder"))   # A named profile's store
store = open_persistence(profile_scope(home=Path("~/.hermes/cache/scratch/test-home").expanduser()))  # <home>/state.db

# Read-only access never creates, migrates or repairs a store
with open_persistence_reader("coder") as reader:
    count = reader.sessions.count_sessions()
```

```python
from persistence.conversation.sessions import NewSession

# Create a new session
store.sessions.create(NewSession(
    session_id="sess_abc123",
    source="cli",
    model="anthropic/claude-sonnet-4.6",
    user_id="user_1",
    parent_session_id=None,  # or previous session ID for lineage
))

# End a session
store.sessions.end("sess_abc123", "user_exit")

# Reopen a session (clear ended_at/end_reason)
store.sessions.reopen("sess_abc123")
```

```python
from persistence.conversation.messages import NewMessage

msg_id = store.messages.append("sess_abc123", NewMessage(
    role="assistant",
    content="Here's the answer...",
    tool_calls=({"id": "call_1", "function": {"name": "terminal", "arguments": "{}"}},),
    token_count=150,
    finish_reason="stop",
    reasoning="Let me think about this...",
))
```

Adapted (not in the official docs): `store.close()` added after the last operation (moved from the first block).

```python
# Stored rows with all metadata (TranscriptRow records; as_wire_row() gives the dict)
rows = store.messages.read_transcript("sess_abc123")

# OpenAI conversation format (for API replay)
conversation = [m.as_openai_message() for m in store.messages.read_conversation("sess_abc123")]
# Returns: [{"role": "user", "content": "..."}, {"role": "assistant", ...}]

store.close()                                      # Each handle releases its reference once
```

Other operations: `store.sessions.set_title` (`TitleConflict` on a duplicate), `store.sessions.resolve_by_title`, `store.sessions.next_title_in_lineage` (returns e.g. `"Fix Docker Build #2"`), `store.search.search_messages`, `store.maintenance.export_session` / `export_all`, `store.maintenance.prune_sessions(older_than_days=..., source=..., media_root=...)` (returns `PruneResult(count, deleted_ids)`), `store.messages.replace_transcript(session_id, [], ReplaceMode.DESTRUCTIVE)` (clear messages), `store.sessions.delete(session_id, media_root=...)`. Code on an asyncio loop uses `store.aio`. `TranscriptRead` and `ConversationRequest` choose the view (active, display or all rows), the page, and whether to read the compression lineage root to tip.

Opening a handle touches no file: the store opens on first use, or at once with `open_persistence(scope, eager=True)`. Handles on one agent share one backend per process; `open_persistence_reader` never creates, migrates or repairs a store.

## Options / Props

Tables in `state.db`:

| Table | Purpose |
|-------|---------|
| `sessions` | Session metadata, token counts, billing; `prompt_cache_clock` (nullable JSON of the latest prompt-cache event) |
| `messages` | Full message history per session |
| `session_model_usage` | Per-model/per-task usage attribution |
| `messages_fts` | FTS5 (content + tool_name + tool_calls) |
| `messages_fts_trigram` | FTS5 trigram tokenizer (CJK / substring) |
| `state_meta` | Key/value metadata |
| `gateway_routing` | Gateway routing metadata |
| `compression_locks` | Cross-process compression locking |
| `async_delegations` | Async delegation bookkeeping |
| `delivery_obligations` | Gateway outbox (lazily created) |
| `runtime_epoch` | Session authority's owner epoch + instance id (one row) |
| `session_admissions` | Durable per-session input FIFO (queued -> started -> terminal; `unknown` on owner loss) |
| `worker_executions` | Managed worker/child/cron/kanban executions bound to a session and epoch |
| `worker_receipts` | Ordered, digest-checked results a managed worker reported |
| `schema_version` | Single-row migration state (current version 31) |

FTS5 query syntax for `search_messages()`:

| Syntax | Example | Meaning |
|--------|---------|---------|
| Keywords | `docker deployment` | Both terms (implicit AND) |
| Quoted phrase | `"exact phrase"` | Exact phrase |
| Boolean OR | `docker OR kubernetes` | Either term |
| Boolean NOT | `python NOT java` | Exclude term |
| Prefix | `deploy*` | Prefix match |

Filters: `source_filter=["cli"]`, `exclude_sources=["telegram", "discord"]`, `role_filter=["user"]`.

Write-contention constants:

```
_WRITE_PATIENCE_S, _TRANSCRIPT_WRITE_PATIENCE_S, _ACTIVITY_WRITE_PATIENCE_S = 20.0, 60.0, 0.5
_WRITE_RETRY_MIN_S, _WRITE_RETRY_MAX_S = 0.020, 0.150
_WRITE_RETRY_SLOW_MIN_S, _WRITE_RETRY_SLOW_MAX_S = 0.250, 1.000
_CHECKPOINT_EVERY_N_WRITES = 50
```

## Notes

- Adapted: `store.close()` ("Each handle releases its reference once") appears in the official first block; here it runs after the last snippet, because the session and message examples use the same `store`.
- Source: https://hermesagent.com/docs/developer-guide/session-storage (pinned to v1.0.3, retrieved 2026-12-13; some facts updated to v1.0.8 on 2026-12-23)
- The agent's gateway is the only writer of canonical sessions: `hermes chat`, the TUI, Desktop (local), the API server, ACP, cron, Bot Chat and Kanban workers are clients that admit input to its session authority over `/api/ws`; out-of-process managed workers write through that owner (`RuntimeSessionStore` RPC) and never open `state.db` for transcript writes. Several processes still open the file: the gateway, read-only browsers (dashboard, `hermes sessions list`), maintenance commands, and writers of non-session tables.
- `session_admissions`, `worker_executions` and `worker_receipts` reference `sessions` with `ON DELETE RESTRICT`: deleting or pruning a session retires its terminal ledger rows in the same transaction and refuses while work is live or `unknown`. An input that was `started` when its owner died becomes `unknown` at the next owner start and is never replayed; its later inputs wait until it is resolved (`prompt.resolve_unknown`).
- `hermes sessions recover` inventories and reports the four runtime-ledger tables (`runtime_epoch`, `session_admissions`, `worker_executions`, `worker_receipts`) as excluded, not copied (a partial ledger could replay started effects or adopt another owner's workers); a full `hermes backup` restore keeps the complete ledger. It also copies the lazily-created `delivery_obligations` ledger when present, with row count verified.
- Dashboard browsing opens `state.db` read-only: GET listing, search, details, messages, statistics and export never create an absent database, quarantine a zero-byte file, reconcile a stale schema, or trigger auto-archive; uninitialized or incompatible stores return HTTP 503 with owner-start/recovery guidance (agent aggregation lists schema failures in a per-agent `errors` list). The agent's gateway initializes and reconciles the store at startup; the standalone `serve` backend keeps its startup reconciliation worker; `sessions.auto_archive` stays active through gateway housekeeping or the standalone maintenance ticker. SQLite WAL readers may still create empty WAL/SHM sidecars or update SHM read marks (`mode=ro` forbids schema/data writes, repair and checkpointing, not live coordination files).
- Each named agent stores its transcript in its own `$HERMES_HOME/state.db`, including when one process (the multiplex gateway, or a `hermes serve`) serves several agents.
- Path: `get_hermes_home() / "state.db"` (context override, then `HERMES_HOME`, then `~/.hermes` / `%LOCALAPPDATA%/hermes`). Named agents use `<root>/profiles/<name>/state.db`. Subprocess spawners must pass `HERMES_HOME` explicitly; changing `HOME` does not select an agent. Use `display_hermes_home()` only for user-facing text.
- Test isolation guard raises before tests open a production `state.db`; `HERMES_STATE_DB_GUARD_BYPASS=1` / `@pytest.mark.live_system_guard_bypass` are test-only escape hatches.
- In-place compaction archives old rows `active=0` and inserts retained context `active=1`; do not delete archive rows as duplicates.
- Session lineage via `parent_session_id` chains (compression splits); recursive CTEs query ancestors/descendants. Batch runner and RL trajectories are not stored here.
- `sessions.user_id` stores the platform sender id, or `<provider>:<user id>` (e.g. `basic:alice`) for authenticated `hermes serve`; empty for anonymous loopback, `subagent`, `cron`, `kanban`.
- `messages` stores `tool_calls` and reasoning detail fields as JSON strings; `api_content` is a byte-fidelity sidecar for prompt-cache-stable replay; `message_uid` is a durable per-message id; `absorbed_message_uids`, `tool_call_uids`, `tool_call_uid` track merges and per-occurrence tool-call ids. Timestamps are Unix epoch floats.
- Migrations: simple column additions are declarative (`_reconcile_columns()`); version-gated chain handles data/FTS changes (e.g. v10 trigram table, v23 FTS redesign, v29/v30 trigram scope reduction, v31 message uids).
- Write contention: 1 s SQLite timeout, time-budgeted retry with jitter, `BEGIN IMMEDIATE`, PASSIVE WAL checkpoint every 50 writes. Handled by the SQLite backend's `StoreHolder` (`persistence/sqlite/_holder.py`). Exhausted budget ends the turn with `session_persistence_failed:locked`; check `~/.hermes/logs/errors.log` for the lock-owner line. Lock detection is by SQLite result code (`storage_errors.is_sqlite_lock_error`); the lock-owner line comes from `persistence/sqlite/_state/lockowners.py`.
- `runtime_epoch` is the store's owner fence: `begin_runtime_epoch()` refuses a bump while another process holds the agent's `gateway.lock` flock, since a stray bump leaves the running gateway failing every write with `stale_epoch` until it restarts (`/reset` does not recover it).
- The data-migration chain stamps `schema_version` once at its end, and not at all while FTS5 is unavailable; a SQLite lock error from a sibling process propagates so the open's lock-patience loop retries the whole open before the stamp.
- Gateway exception-path inputs get an owner marker in `display_metadata`; this is failure-writer arbitration, not exactly-once delivery.

### Migration (v0.22 -> v0.23)

- `messages_fts_cjk` (FTS5 `cjk_unicode61` tokenizer) is no longer listed in the table inventory.

### v1.0.8 additions

- A takeover refuses with `IncompatibleSavedState` when saved state names a feature the build does not know (`state_meta` markers `state_compat.feature.v1.<name>`); this guards only moves between releases that have the check.
- Code outside `persistence/` must use the storage interface (`scripts/ci/check_backend_imports.py` enforces it); test schema changes against a previous-release store.

## Related

- [State DB Recovery](./state-db-recovery.md)
- [Gateway Session Lifecycle](./gateway-session-lifecycle.md)
- [Prompt Assembly](./prompt-assembly.md)
