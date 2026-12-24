---
source: https://dev.meta.ai/docs/cookbook/audit-agent-sessions
---

# Audit and resume agent sessions

Export a Muse Code session as a self-contained JSON audit document, then resume an interrupted run from its append-only log.

## Signature / Usage

Export a session:

```bash
# Pick a session interactively:
muse export

# Most recent session for this workspace, no picker:
muse export --last

# A specific session, to a file you name:
muse export --session c7dfaecc-adf6-4348-87df-95576e15136e --out trajectory.json

# A log file directly, no store lookup:
muse export --session /path/to/session.jsonl

# Share-safe variant (runs payload strings through redaction rules):
muse export --redacted --out share.json
```

The export is byte-deterministic for the same log bytes and flags:

```bash
$ muse export --session c7dfaecc --out a.json
$ muse export --session c7dfaecc --out b.json
$ cmp a.json b.json && echo "byte-identical"
byte-identical
```

Resume the most recent session in the workspace after an interruption:

```bash
muse resume --last
```

## Options / Props

| Flag | Type | Default | Description |
| --- | --- | --- | --- |
| `--last` | — | — | Take the most recent session for this workspace, no picker |
| `--session` | — | — | A session id, or a `session.jsonl` log file path |
| `--out` | — | `trajectory-<timestamp>.json` in the current directory | Write the document to a file you name |
| `--redacted` | — | raw export | Run payload strings through redaction rules so the file is safe to share |

## Notes

- The log is one append-only `session.jsonl` per session under a date-stamped path (`~/.local/share/muse/sessions/YYYY/MM/DD/<session-id>/session.jsonl`). A piped or redirected export is non-interactive and takes the most recent session.
- `muse resume` opens an interactive picker and needs a TTY; for scripts use `muse resume --last` or `muse resume <session-uuid>`. In CI, use `muse exec --session-id <uuid> "Continue the task."` instead: https://dev.meta.ai/docs/muse-code/extending#headless says `muse resume` opens the interactive UI and is not a headless surface, while this recipe offers the two `muse resume` forms for non-interactive resume (see [Headless and CI](../references/extending/headless-and-ci.md)). A resumed effect with an intent record but no terminal record is reported as unknown instead of retried.
- Quit with `/quit` before exporting so the log has an orderly `session.end`; a mid-session export reads `session_terminated_abnormally: true`. `--yolo` leaves no `approval.review` records to walk.
- The recipe's `artifacts/build_ledger.py` and `build_approval_chain.py` helpers and its `ledger_migration/` sample live in the cookbook repository and are not reproduced here.
- Source: https://dev.meta.ai/docs/cookbook/audit-agent-sessions (retrieved 2026-12-24)

## Related

- [Headless and CI run](./headless-ci-exec.md)
- [Session management](../references/usage/session-management.md)
- [Run without guardrails](../references/configuration/run-without-guardrails.md)
