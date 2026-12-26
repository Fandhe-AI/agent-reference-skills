# Persistent Goals

`/goal` gives Hermes a standing objective that survives across turns. After each turn a lightweight judge model checks whether the goal is satisfied; if not, Hermes feeds a continuation prompt back into the same session until the goal is achieved, you pause or clear it, or the turn budget runs out. Hermes' take on the Ralph loop (inspired by Codex CLI 0.128.0's `/goal`).

## Signature / Usage

```text
/goal Fix every failing test in tests/hermes_cli/ and make sure scripts/run_tests.sh passes for that directory
```

Flow: `Goal set (250-turn budget)` -> turn runs -> judge returns `done` / `continue` / `needs_user` / `needs_external` / `blocked` (plus `wait`) -> `Continuing toward goal (1/250)` ... -> `Goal achieved` or `Goal paused - N/250 turns used`.

## Options / Props

| Command | What it does |
|---------|--------------|
| `/goal <text>` | Set (or replace) the goal; starts the first turn immediately. |
| `/goal -- <text>` | Goal text beginning with a control word (e.g. `/goal -- pause the nightly cron`). |
| `/goal draft <text>` | Draft a structured completion contract from a plain-language objective, then set it. |
| `/goal show` | Print the active completion contract. |
| `/goal` / `/goal status` | Show goal, status, turns used. |
| `/goal pause` | Stop auto-continuation without clearing. |
| `/goal resume` | Resume; keeps the turn count (an exhausted budget renews), `/goal resume N` starts a fresh round of N turns (v1.0.8). |
| `/goal clear` | Drop the goal. |
| `/goal wait <pid> [reason]` | Park the loop until a live host PID exits. |
| `/goal unwait` | Drop the wait barrier and resume. |
| `/goal gate add <command>` | Add a quality gate (shell command that must exit 0 before done). |
| `/goal gate add --freeze <path> <command>` | Add a gate and freeze the files it checks, so the agent cannot pass it by editing them (see Freezing what a gate checks below). |
| `/goal gate` / `/goal gate list` | List gates and state. |
| `/goal gate remove <N>` | Remove the Nth gate (1-based). |
| `/goal gate clear` | Remove all gates. |
| `/goal add <text>` | Append an acceptance criterion to the active goal. Requires an active `/goal`. |
| `/goal subgoals` | Show subgoal list. |
| `/goal remove <N>` / `/goal remove all` | Remove the Nth subgoal (1-based) / drop every subgoal but keep the original goal. |

Completion contract fields (all optional): `outcome`, `verification`, `constraints`, `boundaries`, `stop_when`. Inline form:

```text
/goal Migrate auth to JWT
verify: pytest tests/auth passes
constraints: keep the /login response shape unchanged
boundaries: only touch services/auth and its tests
stop when: a DB schema migration is required
```

Recognized prefixes include `verify:`, `verified by:`, `constraints:`, `preserve:`, `boundaries:`, `scope:`, `stop when:`, `blocked:`.

Configuration:

```yaml
goals:
  max_turns: 250

auxiliary:
  goal_judge:
    provider: openrouter
    model: google/gemini-3-flash-preview
```

## Notes

- v1.1.1: if the connection drops while **Edit goal** / **Add criterion** is open, the dialog keeps your text and waits; nothing is sent automatically, and a changed or replaced goal refuses the change.
- Source: https://hermesagent.com/docs/user-guide/features/goals (pinned to v1.0.3, retrieved 2026-12-13; some facts updated to v1.0.8 on 2026-12-23; v1.0.8 -> v1.1.1 differences applied 2026-12-26)
- Judge sees the goal text, the latest final response (its beginning and end for reports over 4,000 characters) with earlier results for checklist items, and live background processes; replies with one-line JSON `{"verdict": "done" | "blocked" | "needs_user" | "needs_external" | "continue" | "wait", "reason": "..."}` (wait verdicts add `wait_on_session` / `wait_on_pid` / `wait_for_seconds`; legacy `{"done": <bool>, "reason": "..."}` still accepted). `blocked` (unachievable as stated) pauses the goal with `🚫 Goal judged unachievable — paused` until `/goal resume` or a replacement `/goal <text>`; replying never restarts it. Judge errors are treated as `continue` (fail-open); the turn budget (`goals.max_turns`, default `250`) is the backstop.
- `needs_user` (v1.0.8): a decision, permission or input is missing. The goal pauses; only a reply submitted after the request is evaluated as an answer (background notifications, earlier messages and the assistant saying you approved something do not count). If your answer resolves the blocker the goal resumes with its remaining budget; `/goal resume` also works.
- `needs_external` (v1.0.8): the only blocker is independently observable, such as whether a file is available. The classic CLI can run read-only checks after roughly 2, 5 and 10 minutes; they consume turns and verify the external condition, they do not give permission. Desktop, TUI and messaging check your replies instead. After three unsuccessful counted checks the goal holds until `/goal resume`. `/goal pause` (or Ctrl+C) also holds until `/goal resume`. All-gates-pass judging now decides done/blocked/needs_user/needs_external/continue/wait.
- Wait barriers: pid/session waits capped at 30 minutes; persisted with the goal; cleared by pause / resume / clear.
- Quality gates run before the judge; a failing gate skips the judge and its exit code plus output tail (~3 KB) become the continuation prompt. Defaults: 3 retries and 5-minute timeout per gate; exhausted gate auto-pauses the goal. On messaging platforms `/goal gate add` requires an explicitly configured gateway admin.
- v1.0.0 renamed `/subgoal` to `/goal add` (`/subgoal` with no args is now `/goal subgoals`, `/subgoal remove <N>` is `/goal remove <N>` and `/subgoal clear` is `/goal remove all`); the official page no longer mentions a `/subgoal` command. On a messaging platform, a `/goal` sent as the caption of a photo or file keeps that attachment on the kickoff turn.
- Goal, contract, subgoals and gates persist in the session store's `state_meta` (`goal:<session_id>`), surviving `/resume` and compression. A new `/goal <text>` replaces the goal and clears subgoals.
- Single-session only: never creates kanban cards. A kanban card created with `--goal` borrows the same continuation engine inside that card's worker session.
- User messages always preempt continuation. Gateway mid-run: `status` / `pause` / `clear` / `wait` / `unwait` are safe; setting a new goal mid-run is rejected (use `/stop` first). ACP does not advertise `/goal`.
- Continuation is a plain user-role message (prompt cache intact).

### Freezing what a gate checks

A gate proves the goal is done only if the agent can't change the check itself. Without a freeze, an agent stuck on a failing test can edit the test until it passes (an assert weakened, the expectation rewritten to match the bug, a `conftest.py` that skips the file), and the gate goes green. `--freeze <path>` hashes the named files or directories when you add the gate:

```
/goal gate add --freeze tests/test_auth.py --freeze tests/fixtures scripts/run_tests.sh tests/test_auth.py
/goal gate add --freeze tests,conftest.py pytest tests
```

- At each turn boundary the gate first re-hashes its frozen paths. If any byte changed, or a file was added, removed or renamed under a frozen directory, the gate fails without running; the agent is told which paths changed and asked to restore them, and the attempt counts toward the gate's retries like any other failure.
- Paths are relative to the directory the gate runs in; quote one that contains spaces (`--freeze "my tests"`). When you add the gate, these are refused: a missing path, a directory with more than 10,000 entries, a directory containing a symlink (freeze the target instead), and a directory containing a repository (freeze the test files, not the repo root).
- Only the cache directories a check regenerates on each run (`__pycache__`, `.pytest_cache`, `.mypy_cache`, `.ruff_cache`) are left out of the snapshot; a stray `.pyc` is included. A frozen gate runs with a fresh private Python bytecode cache (`PYTHONPYCACHEPREFIX`).
- The frozen paths are checked again after the command finishes, and a pass is discarded if one is still changed. A process that swaps a file in and restores it before the command exits is not caught: the freeze is not a sandbox against an agent racing the gate on purpose.
- Freeze every input the check reads that must not change (a root `conftest.py`, `pytest.ini` or a runner script counts too). Freezing is opt-in per gate. To change a frozen file on purpose, `/goal gate remove` the gate and add it again (this takes a new snapshot). `/goal gate list` shows each gate's frozen paths; freezes persist across `/resume` and context compression.

### v1.0.8 additions

- `/goal continue [N]` is an alias of `/goal resume [N]`.
- Desktop: copy and edit the goal text on the card; **✕ Dismiss goal** on finished goals or ones idle for 6 hours (same as `/goal clear`, without confirmation).
- At most one automatic continuation waits at a time; running subagents of the session are waited for, background terminal processes are not; in Desktop, steering, Stop, Escape and `/stop` pause continuation.

## Related

- [Recurring Loops](./loops.md)
- [Kanban Multi-Agent](./kanban.md)
- [Cron Jobs](./cron.md)
